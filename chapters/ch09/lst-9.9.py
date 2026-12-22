# --8<-- [start:lst-9.9]
# path/to/late_chunking.py
import hashlib
from collections import Counter
from typing import List
import torch
from transformers import AutoTokenizer, AutoModel
from pydantic import BaseModel, Field
import numpy as np

class ContextualChunk(BaseModel):
    """Chunk embedding that preserves global document context via hidden states."""
    chunk_id: str
    text: str
    embedding: List[float]
    token_span: tuple[int, int]
    vram_used_mb: float = Field(description="Peak VRAM for transparency")
    
    class Config:
        arbitrary_types_allowed = True

def make_chunk_id(tenant_id: str, document_id: str, content: str, seen: Counter) -> str:
    """The ID from lst-9.22: the same for the same text, unique per tenant and document."""
    content_hash = hashlib.sha256(content.encode()).hexdigest()[:16]
    seen[content_hash] += 1
    return f"{tenant_id}:{document_id}:{content_hash}:{seen[content_hash]}"

class MemorySafeLateChunker:
    """Late Chunking with VRAM monitoring and FlashAttention-2 support.
    
    WARNING: Requires local model weights, and a GPU for FlashAttention-2; on a
    CPU, pass use_flash_attention=False. Not compatible with managed APIs
    (OpenAI, Anthropic, Cohere).
    """
    
    def __init__(
        self, 
        model_name: str = "jinaai/jina-embeddings-v3",
        chunk_size: int = 512,
        use_flash_attention: bool = True,
        model_weight_size_mb: int = 2000,  # 2GB for typical embedding model
        device: str | None = None  # None: the GPU if there is one, else the CPU
    ):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        self.model = AutoModel.from_pretrained(
            model_name, 
            trust_remote_code=True,
            attn_implementation="flash_attention_2" if use_flash_attention else "eager"
        ).to(self.device)
        if use_flash_attention:
            self.model.half()  # FlashAttention-2 does not run in fp32
        self.chunk_size = chunk_size
        self.max_length = 8192
        
        # VRAM cap: refuse documents that would exceed GPU memory
        self.max_vram_mb = 12000  # T4 safe limit (adjust for A100: 40000)
        self.model_base_load_mb = model_weight_size_mb
        self.buffer_factor = 1.2  # CUDA context overhead
    
    def _estimate_vram(self, num_tokens: int) -> float:
        """Estimate peak VRAM usage including BASE MODEL FOOTPRINT.
        
        Flash Attention: O(N) memory (linear)
        Standard Attention: O(N^2) memory (quadratic)
        
        Accounts for:
        - Model weights (loaded once)
        - Activation memory (per forward pass)
        - KV Cache (if applicable)
        - CUDA context (buffer factor)
        """
        d = 768  # Hidden dimension
        
        # Attention memory
        if hasattr(self.model.config, '_attn_implementation') and \
           self.model.config._attn_implementation == "flash_attention_2":
            # FlashAttention-2: no N x N matrix, only fp16 output states
            attention_mb = (num_tokens * d * 2) / (1024 ** 2)  # fp16 = 2 bytes
        else:
            # Quadratic attention: stores full attention matrix
            attention_mb = (num_tokens ** 2 * 4) / (1024 ** 2)
        
        # Total VRAM = (Base Load + Activations) * Buffer
        total_vram = (self.model_base_load_mb + attention_mb) * self.buffer_factor
        
        return total_vram
    
    def encode_document(
        self, text: str, *, tenant_id: str, document_id: str
    ) -> List[ContextualChunk]:
        """Encode full document then slice embeddings into chunks.

        tenant_id comes from your session, never from the document or the model.
        
        Raises:
            MemoryError: If estimated VRAM exceeds safe limit.
            ValueError: If the document is longer than the model can read.
        """
        
        # Tokenize full document, without truncation: a cut document would lose
        # its end and nobody would notice
        inputs = self.tokenizer(
            text, 
            return_tensors="pt", 
            return_offsets_mapping=True
        )
        
        num_tokens = inputs['input_ids'].shape[1]
        if num_tokens > self.max_length:
            raise ValueError(
                f"Document has {num_tokens} tokens (limit: {self.max_length}). Split it first.")
        vram_estimate = self._estimate_vram(num_tokens)
        
        # Hard gate: refuse to process if VRAM would exceed limit
        if vram_estimate > self.max_vram_mb:
            raise MemoryError(
                f"Document requires {vram_estimate:.0f}MB VRAM (limit: {self.max_vram_mb}MB). "
                f"Model base load: {self.model_base_load_mb}MB. "
                f"Use Strategy 4 (Summary Prepending) or enable FlashAttention-2."
            )
        
        # Forward pass: Get contextualized token embeddings
        with torch.no_grad():
            outputs = self.model(**{
                k: v.to(self.device) for k, v in inputs.items() if k != 'offset_mapping'})
            token_embeddings = outputs.last_hidden_state[0]  # Shape: (num_tokens, hidden_size)
        
        # Decode token spans back to text
        offset_mapping = inputs['offset_mapping'][0]
        
        # Slice into chunks
        chunks = []
        seen = Counter()
        num_tokens_actual = token_embeddings.shape[0]
        
        for i in range(0, num_tokens_actual, self.chunk_size):
            end_idx = min(i + self.chunk_size, num_tokens_actual)
            
            # Mean-pool token embeddings for this chunk
            chunk_embedding = token_embeddings[i:end_idx].mean(dim=0)
            
            # Reconstruct text from token offsets. Special tokens such as the closing
            # one have the empty span (0, 0), so skip them.
            spans = [(s, e) for s, e in offset_mapping[i:end_idx].tolist() if e > s]
            if not spans:
                continue  # nothing but special tokens
            chunk_text = text[spans[0][0]:spans[-1][1]]
            
            chunks.append(ContextualChunk(
                chunk_id=make_chunk_id(tenant_id, document_id, chunk_text, seen),
                text=chunk_text,
                embedding=chunk_embedding.cpu().numpy().tolist(),
                token_span=(i, end_idx),
                vram_used_mb=vram_estimate
            ))
        
        return chunks
# --8<-- [end:lst-9.9]
