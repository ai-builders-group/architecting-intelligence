# --8<-- [start:lst-9.8]
# path/to/contextual_prepend.py
import hashlib
from collections import Counter
from typing import List

from pydantic import BaseModel, Field
from openai import OpenAI

client = OpenAI()

class ContextualChunk(BaseModel):
    """Chunk embedding that preserves global document context via prepending."""
    chunk_id: str
    text: str  # Original text (WITHOUT summary)
    embedding: List[float]  # Contextualized embedding (WITH summary)
    token_span: tuple[int, int]  # Approximate: 4 characters per token
    summary_used: str = Field(description="Document summary for provenance")

def make_chunk_id(tenant_id: str, document_id: str, content: str, seen: Counter) -> str:
    """The ID from lst-9.22: the same for the same text, unique per tenant and document."""
    content_hash = hashlib.sha256(content.encode()).hexdigest()[:16]
    seen[content_hash] += 1
    return f"{tenant_id}:{document_id}:{content_hash}:{seen[content_hash]}"

class ContextualPrependSplitter:
    """Managed API-compatible alternative to Late Chunking.
    
    Achieves context preservation by prepending document summaries
    to chunks during embedding, without requiring hidden state access.
    """
    
    def __init__(
        self, 
        chunk_size: int = 512,
        summary_model: str = "gpt-6-luna",
        embedding_model: str = "text-embedding-3-large"
    ):
        self.chunk_size = chunk_size
        self.summary_model = summary_model
        self.embedding_model = embedding_model
    
    def process_document(
        self, text: str, *, tenant_id: str, document_id: str
    ) -> List[ContextualChunk]:
        """Embed document with contextual prepending. tenant_id comes from your session."""
        
        # Step 1: Generate document-level summary (ONCE)
        summary = self._generate_summary(text)
        
        # Step 2: Chunk the text (using deterministic splitter)
        from langchain_text_splitters import RecursiveCharacterTextSplitter
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size * 4,  # Rough token-to-char
            chunk_overlap=100,
            add_start_index=True  # Where each chunk really begins
        )
        documents = splitter.create_documents([text])
        raw_chunks = [doc.page_content for doc in documents]
        starts = [doc.metadata["start_index"] for doc in documents]
        
        # Step 3: Prepend summary and embed
        contextualized_chunks = []
        seen = Counter()
        for i, chunk in enumerate(raw_chunks):
            # Prepend summary to chunk for embedding
            ctx_text = f"{summary}\n\n{chunk}"
            
            # Embed the contextualized text
            response = client.embeddings.create(
                model=self.embedding_model,
                input=ctx_text
            )
            
            contextualized_chunks.append(ContextualChunk(
                chunk_id=make_chunk_id(tenant_id, document_id, chunk, seen),
                text=chunk,  # Store ORIGINAL (for generation)
                embedding=response.data[0].embedding,
                token_span=(starts[i] // 4, (starts[i] + len(chunk)) // 4),
                summary_used=summary
            ))
        
        return contextualized_chunks
    
    def _generate_summary(self, text: str) -> str:
        """Generate a concise document summary."""
        response = client.chat.completions.create(
            model=self.summary_model,
            messages=[{
                "role": "system",
                "content": "Summarize this document in 100-150 tokens. Focus on key topics, entities, and purpose."
            }, {
                "role": "user",
                "content": text[:8000]  # Limit input for cost control
            }],
            reasoning_effort="none",  # Reasoning tokens would count against the limit
            max_completion_tokens=200
        )
        summary = response.choices[0].message.content
        if not summary or not summary.strip():  # A refusal or an empty reply
            raise ValueError("no summary: the chunks would lose their document context")
        return summary
# --8<-- [end:lst-9.8]
