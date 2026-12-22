# --8<-- [start:lst-9.1]
# src/ingestion/triage_classifier.py
from pydantic import BaseModel, Field
from typing import Literal
import torch
import torchvision.models as models
import torchvision.transforms as transforms
from safetensors.torch import load_file
from PIL import Image
import numpy as np

class VisualComplexity(BaseModel):
    """
    Output of the lightweight triage classifier.
    All metrics are deterministic image processing features.
    """
    has_tables: bool = Field(description="Grid-like structure detected")
    has_charts: bool = Field(description="Non-text visual elements detected")
    text_density: float = Field(ge=0.0, le=1.0, description="Fraction of pixels with high gradient variance")
    layout_columns: int = Field(ge=1, description="Number of detected text columns")
    complexity_score: float = Field(description="Weighted composite score, below 0 for plain prose")
    
class PageRoute(BaseModel):
    """Decision output for routing logic."""
    pipeline: Literal["fast_ocr", "vlm_single", "vlm_ensemble"]
    reasoning: str
    estimated_cost: float = Field(description="Cost in USD")
    estimated_latency: float = Field(description="Latency in seconds")

class LightweightTriageClassifier:
    """
    Vision-only page complexity classifier using image processing heuristics.
    Operates in <20ms on CPU, <5ms on GPU.
    
    Architecture: EfficientNet-B0 (5.3M params) fine-tuned on DocBank dataset.
    Two independent sigmoid outputs: whether the page has tables (has_tables)
    and whether it has charts (has_charts).
    """
    
    def __init__(self, model_path: str = "models/efficientnet_triage.safetensors"):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        
        # Build EfficientNet-B0 with two outputs (tables, charts), then load safetensors weights
        self.model = models.efficientnet_b0(weights=None, num_classes=2)
        self.model.load_state_dict(load_file(model_path))
        self.model.to(self.device)
        self.model.eval()
        
        # Image preprocessing pipeline
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                               std=[0.229, 0.224, 0.225])
        ])
        
        # Hand-set weights for composite scoring (example values, not calibrated here)
        self.weights = {
            "tables": 3.0,
            "charts": 2.0,
            "columns": 1.5,
            "text_density": -1.0  # High density = simple prose
        }
    
    def analyze(self, image: Image.Image) -> VisualComplexity:
        """
        Computes visual complexity using deterministic image features.
        """
        # Neural classification (table/chart detection)
        has_tables, has_charts = self._detect_structures(image)
        
        # Image processing heuristics
        text_density = self._compute_text_density(image)
        layout_columns = self._detect_columns(image)
        
        # Composite scoring
        complexity_score = (
            self.weights["tables"] * has_tables +
            self.weights["charts"] * has_charts +
            self.weights["columns"] * (layout_columns - 1) +
            self.weights["text_density"] * text_density
        )
        
        return VisualComplexity(
            has_tables=has_tables,
            has_charts=has_charts,
            text_density=text_density,
            layout_columns=layout_columns,
            complexity_score=complexity_score
        )
    
    def route(self, complexity: VisualComplexity) -> PageRoute:
        """
        Deterministic routing logic based on complexity score.
        """
        score = complexity.complexity_score
        
        # Example thresholds (set your own from your data)
        if score < 2.5:
            return PageRoute(
                pipeline="fast_ocr",
                reasoning="Text-heavy prose, no complex structures",
                estimated_cost=0.001,  # Tesseract
                estimated_latency=0.2
            )
        elif score < 7.0:
            return PageRoute(
                pipeline="vlm_single",
                reasoning="Moderate complexity (tables or charts)",
                estimated_cost=0.001,  # Self-hosted Llama-3.2
                estimated_latency=1.5
            )
        else:
            return PageRoute(
                pipeline="vlm_ensemble",
                reasoning="High complexity (financial/tabular with precision requirement)",
                estimated_cost=0.0079,  # Cascade: 2 cheap reads + 0.30 tiebreak share of VLM
                estimated_latency=2.5
            )
    
    def _detect_structures(self, image: Image.Image) -> tuple[bool, bool]:
        """
        Uses EfficientNet-B0 for fast binary classification.
        Returns (has_tables, has_charts).
        """
        # Scans can be grayscale, 1-bit or RGBA; the network needs three channels
        img_tensor = self.transform(image.convert("RGB")).unsqueeze(0).to(self.device)
        
        with torch.no_grad():
            logits = self.model(img_tensor)
            probs = torch.sigmoid(logits).cpu().numpy()[0]
        
        # Example binary thresholds (low, so they favor false positives)
        has_tables = probs[0] > 0.3
        has_charts = probs[1] > 0.3
        
        return has_tables, has_charts
    
    def _compute_text_density(self, image: Image.Image) -> float:
        """
        Deterministic heuristic: text regions have high gradient variance.
        """
        gray = np.array(image.convert('L'))
        
        # First differences (a simple edge measure, not Sobel)
        # Cast first so uint8 differences cannot wrap around
        gray = gray.astype(np.int16)
        gradient_x = np.abs(np.diff(gray, axis=1))
        gradient_y = np.abs(np.diff(gray, axis=0))
        
        # Text regions have moderate gradient variance
        variance = np.var(gradient_x) + np.var(gradient_y)
        
        # Normalize to [0, 1] (10000 is an example constant)
        normalized = min(variance / 10000.0, 1.0)
        return normalized
    
    def _detect_columns(self, image: Image.Image) -> int:
        """
        Detects multi-column layout using X-projection histogram clustering.
        """
        gray = np.array(image.convert('L'))
        
        # Binarize (Otsu's method)
        threshold = gray.mean()
        binary = (gray < threshold).astype(np.uint8)
        
        # X-projection: count black pixels per column
        x_projection = binary.sum(axis=0)
        
        # Detect valleys (white space between columns): near-empty runs between
        # inked pixel columns, so the page margins do not count
        inked = np.flatnonzero(x_projection >= 0.05 * x_projection.max())
        gaps = np.diff(inked) - 1
        # Example minimum of 1.5% of the page width, wider than a word space
        valleys = np.flatnonzero(gaps >= 0.015 * len(x_projection))
        
        # Number of columns = parts between valleys that are large enough for text.
        # Bullets and list numbers are too narrow; the words of a large title cover too
        # few rows. Example minimum: 6% of the page width and 15% of its height
        columns = 0
        for part in np.split(inked, valleys + 1):
            y_projection = binary[:, part[0]:part[-1] + 1].sum(axis=1)
            filled = y_projection >= max(0.05 * y_projection.max(), 1)
            width = part[-1] - part[0] + 1
            if width >= 0.06 * len(x_projection) and filled.mean() >= 0.15:
                columns += 1
        return max(columns, 1)
# --8<-- [end:lst-9.1]
