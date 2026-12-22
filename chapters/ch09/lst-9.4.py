# --8<-- [start:lst-9.4]
# src/ingestion/table_verifier.py
import math
import re
import unicodedata
from pydantic import BaseModel, Field
from typing import Literal

class VerificationReport(BaseModel):
    """
    Output of deterministic table verification.
    """
    is_valid: bool
    errors: list[str] = Field(default_factory=list)
    discrepancies: list[tuple[int, int, float]] = Field(
        default_factory=list,
        description="List of (row, col, discrepancy_amount)"
    )
    requires_reflection: bool
    requires_human: bool

PLACEHOLDER = re.compile(r"\s*(?:n/?a|none|null|nil|tbd|[?\-\u2012-\u2015])?\s*", re.IGNORECASE)

class TableVerifier:
    """
    Deterministic verification of table arithmetic.
    """
    
    def verify(self, table: StructuredTable | None) -> VerificationReport:
        """
        Checks row sums and column sums against extracted totals.
        """
        if table is None:
            return VerificationReport(
                is_valid=False,
                errors=["no table to verify"],
                requires_reflection=False,
                requires_human=True
            )
        
        errors = []
        discrepancies = []
        
        # Detect totals row (heuristic: last row or contains keyword "total")
        totals_row = self._detect_totals_row(table)
        
        # Row labels are text, not numbers: identified by content, never by position
        label_cols = self._label_columns(table)
        
        sums_checked = 0
        if totals_row is not None:
            # Verify each column sum
            for col in range(table.num_cols):
                if col in label_cols:
                    continue
                total = table.get_cell(totals_row, col)
                if total is None or total.numeric_value is None:
                    errors.append(f"Column {col} has no readable total in row {totals_row}")
                    discrepancies.append((totals_row, col, 0.0))
                    continue
                sums_checked += 1
                is_valid, discrepancy = table.verify_column_sum(col, totals_row)
                
                if not is_valid:
                    errors.append(
                        f"Column {col} sum mismatch: discrepancy={discrepancy:.2f}"
                    )
                    discrepancies.append((totals_row, col, discrepancy))
        
        # Detect totals column (heuristic: last column or contains keyword)
        totals_col = self._detect_totals_column(table)
        
        if totals_col is not None:
            for row in range(table.num_rows):
                sum_cell = table.get_cell(row, totals_col)
                if sum_cell and sum_cell.is_header and sum_cell.value_type == "text":
                    continue  # the column's own heading, not a sum
                sums_checked += 1
                is_valid, discrepancy = table.verify_row_sum(row, totals_col)
                
                if not is_valid:
                    errors.append(
                        f"Row {row} sum mismatch: discrepancy={discrepancy:.2f}"
                    )
                    discrepancies.append((row, totals_col, discrepancy))
        
        # A table that passed no sum was not cross-footed: it cannot pass
        if sums_checked == 0:
            errors.append("No row or column sum was checked")
        
        # A cell the sums would leave out is an error, not a zero
        for cell in table.cells:
            text_header = cell.is_header and cell.value_type == "text"
            if not text_header and self._unread_number(cell):
                errors.append(
                    f"Cell ({cell.row_index}, {cell.col_index}) is not a readable number"
                )
        
        # Decision logic
        max_discrepancy = max([d for _, _, d in discrepancies], default=0.0)
        
        requires_reflection = len(errors) > 0 and max_discrepancy < 100.0
        requires_human = len(errors) > 0 and max_discrepancy >= 100.0
        
        return VerificationReport(
            is_valid=(len(errors) == 0),
            errors=errors,
            discrepancies=discrepancies,
            requires_reflection=requires_reflection,
            requires_human=requires_human
        )
    
    @staticmethod
    def _looks_numeric(cell: TableCell) -> bool:
        """Text that reads as a number once currency, percent and parentheses are stripped."""
        text = "".join(
            ch for ch in cell.value if ch != "%" and unicodedata.category(ch) != "Sc"
        ).strip()
        if text.startswith("(") and text.endswith(")"):
            text = text[1:-1].strip()
        return bool(re.fullmatch(r"[+\-\u2212]?[\d,.\s_]*\d[\d,.\s_]*[+\-\u2212]?", text))
    
    @staticmethod
    def _unread_number(cell: TableCell) -> bool:
        """A number cell without a finite value, or other text that looks like one."""
        if cell.value_type in ("number", "currency"):
            return cell.numeric_value is None or not math.isfinite(cell.numeric_value)
        as_number = cell.model_copy(update={"value_type": "number"})
        return TableVerifier._looks_numeric(cell) and ConsensusExtractor._number(as_number) is None
    
    @staticmethod
    def _label_columns(table: StructuredTable) -> set[int]:
        """
        Columns inferred to hold row labels: every body cell is text that does not look
        like a number, and at least one is a word, not a placeholder such as N/A or a dash.
        A column of placeholders is a value column with missing values, so it is checked.
        Limit: the inference is by content alone. A value column read entirely as words
        is taken for labels and left out of the sums; only the check that some sum ran
        stops a table where every column was left out.
        """
        labels = set()
        for col in range(table.num_cols):
            body = [c for c in table.cells if c.col_index == col and not c.is_header]
            if (body and all(c.value_type == "text" and not TableVerifier._looks_numeric(c)
                             for c in body)
                    and any(not PLACEHOLDER.fullmatch(c.value) for c in body)):
                labels.add(col)
        return labels
    
    def _detect_totals_row(self, table: StructuredTable) -> int | None:
        """
        Heuristic: first body row with a 'total' keyword, else the last row.
        """
        for row in range(table.num_rows):
            for col in range(table.num_cols):
                cell = table.get_cell(row, col)
                if cell and not cell.is_header and "total" in cell.value.lower():
                    return row
        
        # Default: last row
        return table.num_rows - 1 if table.num_rows > 0 else None
    
    def _detect_totals_column(self, table: StructuredTable) -> int | None:
        """
        Heuristic: first column whose heading contains 'total'.
        A 'Total' row label sits in the label column and does not make it a totals column.
        """
        label_cols = self._label_columns(table)
        for col in range(table.num_cols):
            if col in label_cols:
                continue
            for row in range(table.num_rows):
                cell = table.get_cell(row, col)
                if cell and cell.is_header and "total" in cell.value.lower():
                    return col
        
        return None  # No totals column detected

async def extract_with_verification(
    image_bytes: bytes,
    page_num: int,
    image_quality: "ImageQualityMetrics",
    consensus_extractor: ConsensusExtractor,
    verifier: TableVerifier,
    reflection_fn: callable
) -> StructuredTable | None:
    """
    Full pipeline: cascade extraction → verification → reflection → escalation.
    """
    # Step 1: Active Cascade extraction
    consensus_result = await consensus_extractor.extract_with_cascade(
        image_bytes, page_num, image_quality
    )
    
    # No table: no verifier call and no reflection
    if consensus_result.consensus_table is None:
        if consensus_result.agreement_level == "unanimous":
            return None
        raise HumanEscalationRequired(
            reason=f"No table read on page {page_num}",
            errors=["no table to verify"],
            consensus_uncertainty=consensus_result.uncertainty_score,
            table_candidate=None,
            readings=consensus_result.readings
        )
    
    # Step 2: Deterministic verification
    verification = verifier.verify(consensus_result.consensus_table)
    
    candidate_errors = verification.errors
    
    # An escalated page goes to a human whatever reflection would say: don't buy it
    if consensus_result.agreement_level == "escalated":
        raise HumanEscalationRequired(
            reason=f"Page {page_num} was escalated",
            errors=candidate_errors,
            consensus_uncertainty=consensus_result.uncertainty_score,
            table_candidate=consensus_result.consensus_table,
            readings=consensus_result.readings
        )
    
    # Step 3: Self-correction loop
    if verification.requires_reflection:
        # Trigger reflection prompt with error details
        corrected_table = await reflection_fn(
            image_bytes,
            consensus_result.consensus_table,
            verification.errors
        )
        
        # Re-verify
        verification = verifier.verify(corrected_table)
        
        # Then the gate's own check, whatever verifier the caller passed
        if verification.is_valid:
            verification = TableVerifier().verify(corrected_table)
        
        if (verification.is_valid
                and consensus_result.agreement_level != "escalated"):
            return corrected_table
    
    # Step 4: HITL escalation
    if (
        not verification.is_valid
        or consensus_result.agreement_level == "escalated"
    ):
        raise HumanEscalationRequired(
            reason=f"Table verification failed on page {page_num}",
            errors=candidate_errors,
            consensus_uncertainty=consensus_result.uncertainty_score,
            table_candidate=consensus_result.consensus_table,
            readings=consensus_result.readings
        )
    
    return consensus_result.consensus_table

class HumanEscalationRequired(Exception):
    """Raised when verification and reflection both fail."""
    def __init__(
        self,
        reason: str,
        errors: list[str],
        consensus_uncertainty: float | None,
        table_candidate: StructuredTable | None,
        readings: "list[CellReading] | None" = None
    ):
        self.reason = reason
        self.errors = errors
        self.consensus_uncertainty = consensus_uncertainty
        self.table_candidate = table_candidate
        self.readings = readings or []
        super().__init__(reason)
# --8<-- [end:lst-9.4]
