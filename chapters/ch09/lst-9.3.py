# --8<-- [start:lst-9.3]
# src/ingestion/consensus_extractor.py
from pydantic import BaseModel, Field
from typing import Literal, Optional
import asyncio
import math
import re
from decimal import Decimal, InvalidOperation
import numpy as np
from scipy.optimize import linear_sum_assignment

class CascadeConfig(BaseModel):
    """Prices the cascade charges to a page."""
    c_vlm: float = Field(ge=0.0, description="USD per tiebreaker page: image plus output tokens")

class CellReading(BaseModel):
    """What one model read in one cell, kept when the models can't agree on it."""
    row_index: int
    col_index: int
    model: Literal["a", "b", "tiebreaker"]
    extracted_by: str
    value: str

class ConsensusResult(BaseModel):
    """
    Output of the Active Cascade consensus algorithm.
    """
    consensus_table: Optional[StructuredTable] = Field(
        description="None if no model read a table"
    )
    uncertainty_score: Optional[float] = Field(
        ge=0.0,
        description="Largest relative difference between readings of a cell "
                    "(1.0 at most, and for text); None if there was nothing to compare"
    )
    agreement_level: Literal["unanimous", "within_threshold", "majority", "escalated"]
    used_expensive_model: bool = Field(description="True if Tier 3 was invoked")
    divergent_cells: list[tuple[int, int]] = Field(
        default_factory=list,
        description="(row, col) of cells the models read differently"
    )
    readings: list[CellReading] = Field(
        default_factory=list,
        description="Each model's own reading of the cells in dispute"
    )
    cost_usd: float = Field(description="Total inference cost for this page")

class ConsensusExtractor:
    """
    Active Cascade architecture for vision extraction.
    Runs 2× Llama-3.2-Vision (cheap, self-hosted) first.
    Only invokes GPT-4o (expensive, tiebreaker) on disagreement.
    
    ambiguity_threshold is the largest relative difference between two readings
    of a cell that doesn't escalate the page. 0.0 escalates any difference. Above
    it, the reading with the higher calibrated confidence stands, unchanged; the
    cell is still listed with both readings. Equal confidence escalates.
    """
    
    def __init__(
        self,
        llama_client_a: callable,
        llama_client_b: callable,
        gpt4o_client: callable,
        ambiguity_threshold: float = 0.0,
        iou_threshold: float = 0.85,
        calibrator: Optional["ConfidenceCalibrator"] = None,
        *,
        config: CascadeConfig
    ):
        if not 0.0 <= ambiguity_threshold < 1.0:
            raise ValueError("ambiguity_threshold must be at least 0.0 and below 1.0")
        self.llama_a = llama_client_a
        self.llama_b = llama_client_b
        self.gpt4o = gpt4o_client
        self.config = config
        self.ambiguity_threshold = ambiguity_threshold
        self.iou_threshold = iou_threshold
        self.calibrator = calibrator
    
    async def extract_with_cascade(
        self,
        image_bytes: bytes,
        page_num: int,
        image_quality: "ImageQualityMetrics"
    ) -> ConsensusResult:
        """
        Orchestrates the Active Cascade: cheap models first, expensive on demand.
        """
        cost = 0.0
        
        # Step 1: Parallel extraction with cheap models
        task_a = self.llama_a(image_bytes, page_num)
        task_b = self.llama_b(image_bytes, page_num)
        
        result_a, result_b = await asyncio.gather(task_a, task_b)
        cost += 2 * 0.001  # $0.001 per self-hosted inference
        
        # Step 2: Calibrate confidence scores based on image quality
        if self.calibrator:
            result_a.extraction_confidence = self.calibrator.calibrate_confidence(
                result_a.extraction_confidence, image_quality
            )
            result_b.extraction_confidence = self.calibrator.calibrate_confidence(
                result_b.extraction_confidence, image_quality
            )
        
        # Step 3: Spatial alignment using Hungarian Algorithm
        tables_a = self._readings(result_a)
        tables_b = self._readings(result_b)
        if tables_a and tables_b:
            table_a = tables_a[0]
            table_b = tables_b[0]
            
            aligned_pairs, mean_iou = self._align_cells_spatial(table_a, table_b)
            
            # Step 4: Check for agreement
            conf_a, conf_b = result_a.extraction_confidence, result_b.extraction_confidence
            consensus_table, spread, divergent_cells, readings, settled = self._compute_consensus(
                aligned_pairs, (("a", table_a, conf_a), ("b", table_b, conf_b))
            )
            # Not comparable, or a difference no confidence settles: fails at any threshold
            uncertainty = spread if spread is not None and settled else math.inf
            
            # Step 5: Deterministic verification (cross-footing)
            verifier = TableVerifier()
            verification = verifier.verify(consensus_table)
            
            # Step 6: Decision gate - do we need the expensive model?
            needs_escalation = (
                mean_iou < self.iou_threshold or
                not verification.is_valid or
                uncertainty > self.ambiguity_threshold or
                min(
                    result_a.extraction_confidence, result_b.extraction_confidence
                ) < 0.7
            )
            
            if needs_escalation:
                # Step 7: Invoke expensive tiebreaker
                result_gpt = await self.gpt4o(image_bytes, page_num)
                cost += self.config.c_vlm
                
                if self.calibrator:
                    result_gpt.extraction_confidence = self.calibrator.calibrate_confidence(
                        result_gpt.extraction_confidence, image_quality
                    )
                
                # Re-compute consensus with all three models
                table_gpt = (self._readings(result_gpt) or [None])[0]
                if table_gpt is not None:
                    aligned_all = self._align_three_models(table_a, table_b, table_gpt)
                    merged, spread_3, more, seen, _ = self._compute_consensus(
                        aligned_all,
                        (("a", table_a, conf_a), ("b", table_b, conf_b),
                         ("tiebreaker", table_gpt, result_gpt.extraction_confidence))
                    )
                    # No cell matched in all three: keep the A-B result
                    if merged is not None:
                        consensus_table = merged
                        spread = max(spread or 0.0, spread_3)
                        divergent_cells = divergent_cells + [
                            c for c in more if c not in divergent_cells]
                        readings = readings + [r for r in seen if r not in readings]
                if consensus_table is None:
                    # Nothing matched: one model's own table, and every reading
                    consensus_table = table_gpt or table_a
                    readings = (
                        self._all(table_a, "a") + self._all(table_b, "b")
                        + self._all(table_gpt, "tiebreaker")
                    )
                
                agreement_level = "escalated"
                used_expensive = True
            else:
                agreement_level = "within_threshold" if divergent_cells else "unanimous"
                used_expensive = False
        else:
            # No table from at least one model: no cells to match, so neither
            # IoU nor cross-footing is checked here.
            one_sided = bool(tables_a) != bool(tables_b)
            candidate = (tables_a or tables_b or [None])[0]
            # A table against none is a disagreement with no spread to measure
            spread = None if one_sided else 0.0
            divergent_cells = []
            readings = (
                self._all(tables_a[0] if tables_a else None, "a")
                + self._all(tables_b[0] if tables_b else None, "b")
            )
            confidences = (result_a.extraction_confidence, result_b.extraction_confidence)
            used_expensive = (
                spread is None or min(confidences) < 0.7)
            if used_expensive:
                tiebreak = await self.gpt4o(image_bytes, page_num)
                cost = cost + self.config.c_vlm
                tables_gpt = self._readings(tiebreak)
                if tables_gpt:
                    if candidate is None:  # A and B saw no table, the tiebreaker did
                        spread = None
                    candidate = tables_gpt[0]
                    readings = readings + self._all(candidate, "tiebreaker")
            agreement_level = "escalated" if used_expensive else "unanimous"
            consensus_table = candidate
        
        return ConsensusResult(
            consensus_table=consensus_table,
            uncertainty_score=spread,
            agreement_level=agreement_level,
            used_expensive_model=used_expensive,
            divergent_cells=divergent_cells,
            readings=readings,
            cost_usd=cost
        )
    
    @staticmethod
    def _readings(result: "PageExtraction") -> list[StructuredTable]:
        """Tables with at least one cell: a table without cells is not a reading."""
        return [t for t in result.tables if t.cells]
    
    def _align_cells_spatial(
        self,
        table_a: StructuredTable,
        table_b: StructuredTable
    ) -> tuple[list[tuple[TableCell, TableCell]], float]:
        """
        Uses the Hungarian Algorithm to find optimal cell matching via IoU.
        Returns (aligned_pairs, mean_iou).
        """
        cells_a = table_a.cells
        cells_b = table_b.cells
        
        # Build cost matrix (1 - IoU)
        n_a = len(cells_a)
        n_b = len(cells_b)
        cost_matrix = np.zeros((n_a, n_b))
        
        for i, cell_a in enumerate(cells_a):
            for j, cell_b in enumerate(cells_b):
                iou = cell_a.bbox.iou(cell_b.bbox)
                cost_matrix[i, j] = 1.0 - iou
        
        # Apply Hungarian Algorithm
        row_indices, col_indices = linear_sum_assignment(cost_matrix)
        
        # Extract aligned pairs with sufficient IoU
        aligned_pairs = []
        iou_scores = []
        
        for i, j in zip(row_indices, col_indices):
            iou = 1.0 - cost_matrix[i, j]
            if iou >= 0.5:  # Minimum threshold for valid match
                aligned_pairs.append((cells_a[i], cells_b[j]))
                iou_scores.append(iou)
        
        mean_iou = np.mean(iou_scores) if iou_scores else 0.0
        
        return aligned_pairs, mean_iou
    
    @staticmethod
    def _all(table: Optional[StructuredTable], model: str) -> list[CellReading]:
        """Every cell of one model's table, as that model read it."""
        return [] if table is None else [
            ConsensusExtractor._reading(c, model, table.extracted_by) for c in table.cells]
    
    @staticmethod
    def _reading(cell: TableCell, model: str, extracted_by: str, at=None) -> CellReading:
        row, col = at or (cell.row_index, cell.col_index)
        return CellReading(row_index=row, col_index=col, model=model,
                           extracted_by=extracted_by, value=cell.value)
    
    @staticmethod
    def _plain(text: str) -> str:
        """A number without its currency sign, or one separator that groups in threes.
        
        Any other comma or space may mean something else ("1,5", "1 5"), so it stays.
        """
        text = re.sub(r"^([+-]?)[$€£¥]\s*", r"\1", text.strip())
        text = re.sub(r"\s*[$€£¥]$", "", text)
        grouped = re.fullmatch(
            r"[+-]?[0-9]{1,3}([, \u00a0\u2009\u202f])[0-9]{3}(\1[0-9]{3})*([.][0-9]+)?", text
        )
        return text.replace(grouped[1], "") if grouped else text
    
    @classmethod
    def _number(cls, cell: TableCell) -> Optional[Decimal]:
        """Exact value of a numeric cell that a float can hold; never rounded."""
        text = cls._plain(cell.value)
        if cell.value_type not in ("number", "currency") or "_" in text:
            return None
        try:
            value = Decimal(text)
        except InvalidOperation:
            return None
        return value if value.is_finite() and math.isfinite(float(value)) else None
    
    @classmethod
    def _difference(cls, cell_x: TableCell, cell_y: TableCell) -> float:
        """0.0 if two models read the same value, else the relative difference, at most 1.0."""
        x, y = cls._number(cell_x), cls._number(cell_y)
        signs = [{ch for ch in c.value if ch in "$€£¥"} for c in (cell_x, cell_y)]
        if x is not None and y is not None:
            if signs[0] != signs[1]:
                return 1.0
            if x == y:
                return 0.0
            # Never 0.0 for two different numbers, however close
            return max(min(float(abs(x - y) / max(abs(x), abs(y))), 1.0), math.ulp(0.0))
        if {cell_x.value_type, cell_y.value_type} <= {"number", "currency"}:
            return 0.0 if cell_x.value.strip() == cell_y.value.strip() else 1.0
        # Text: only runs of whitespace are normalised
        return 0.0 if cell_x.value.split() == cell_y.value.split() else 1.0
    
    def _compute_consensus(
        self,
        aligned: list[tuple[TableCell, ...]],
        sources: tuple[tuple[str, StructuredTable, float], ...]
    ) -> tuple[Optional[StructuredTable], Optional[float], list[tuple[int, int]],
               list[CellReading], bool]:
        """
        Never computes a value. Readings that agree: keep the first. That differ
        within the threshold: keep the one with the highest confidence. Otherwise
        the cell is emptied. Every differing cell is listed with all its readings.
        """
        consensus_cells, divergent_cells, readings, spreads = [], [], [], []
        settled = True
        confidences = [confidence for _, _, confidence in sources]
        top = max(confidences)
        table_a = sources[0][1]
        
        for cells in aligned:
            cell = cells[0]
            spread = max(
                self._difference(x, y) for n, x in enumerate(cells) for y in cells[n + 1:]
            )
            spreads.append(spread)
            at = (cell.row_index, cell.col_index)
            if spread > 0.0:
                divergent_cells.append(at)
                readings += [
                    self._reading(c, role, table.extracted_by, at)
                    for c, (role, table, _) in zip(cells, sources)]
            if spread > 0.0 and confidences.count(top) > 1:
                settled = False
            if spread > self.ambiguity_threshold or (spread > 0.0 and not settled):
                consensus_cells.append(cell.model_copy(update={
                    "value": "", "value_type": "empty", "numeric_value": None,
                    "confidence": 0.0}))
                continue
            if spread > 0.0:
                cell = cells[confidences.index(top)]
            number = self._number(cell)
            consensus_cells.append(cell.model_copy(update={
                "row_index": at[0], "col_index": at[1],
                "numeric_value": None if number is None else float(number)}))
        
        if not consensus_cells:
            return None, None, [], [], True
        consensus_table = StructuredTable(
            table_id=table_a.table_id,
            page_number=table_a.page_number,
            cells=consensus_cells,
            num_rows=max(c.row_index for c in consensus_cells) + 1,
            num_cols=max(c.col_index for c in consensus_cells) + 1,
            table_bbox=table_a.table_bbox,
            table_type=table_a.table_type,
            extracted_by="consensus_cascade"
        )
        return consensus_table, max(spreads), divergent_cells, readings, settled
    
    def _align_three_models(
        self,
        table_a: StructuredTable,
        table_b: StructuredTable,
        table_c: StructuredTable
    ) -> list[tuple[Optional[TableCell], Optional[TableCell], Optional[TableCell]]]:
        """
        Three-way alignment: align A-B, then align consensus to C.
        """
        # Align A and B
        pairs_ab, _ = self._align_cells_spatial(table_a, table_b)
        
        # Create virtual "consensus" cells from A-B pairs
        consensus_cells_ab = []
        for cell_a, cell_b in pairs_ab:
            avg_bbox = BoundingBox(
                x1=(cell_a.bbox.x1 + cell_b.bbox.x1) / 2,
                y1=(cell_a.bbox.y1 + cell_b.bbox.y1) / 2,
                x2=(cell_a.bbox.x2 + cell_b.bbox.x2) / 2,
                y2=(cell_a.bbox.y2 + cell_b.bbox.y2) / 2
            )
            consensus_cells_ab.append((cell_a, cell_b, avg_bbox))
        
        # Align consensus_ab to C
        cells_c = table_c.cells
        n_ab = len(consensus_cells_ab)
        n_c = len(cells_c)
        cost_matrix = np.zeros((n_ab, n_c))
        
        for i, (_, _, bbox_ab) in enumerate(consensus_cells_ab):
            for j, cell_c in enumerate(cells_c):
                iou = bbox_ab.iou(cell_c.bbox)
                cost_matrix[i, j] = 1.0 - iou
        
        row_indices, col_indices = linear_sum_assignment(cost_matrix)
        
        aligned_triples = []
        for i, j in zip(row_indices, col_indices):
            iou = 1.0 - cost_matrix[i, j]
            if iou >= 0.5:
                cell_a, cell_b, _ = consensus_cells_ab[i]
                cell_c = cells_c[j]
                aligned_triples.append((cell_a, cell_b, cell_c))
        
        return aligned_triples
# --8<-- [end:lst-9.3]
