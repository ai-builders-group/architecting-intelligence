# --8<-- [start:lst-10.3]
# src/08_retrieval_topology/dense_retriever.py
import asyncio
import json
from typing import Any
import asyncpg
from datetime import datetime, UTC

class DenseRetriever:
    """Baseline: Pure vector similarity using pgvector."""
    
    def __init__(self, pool: asyncpg.Pool, embedding_model: str = "text-embedding-3-small"):
        self.pool = pool
        self.embedding_model = embedding_model
    
    async def retrieve(
        self,
        query: str,
        tenant_id: str,
        top_k: int = 5,
        filters: dict[str, str] | None = None,
        *,
        acl_groups: list[str],
    ) -> list[ChildChunk]:
        """Cosine similarity search with optional metadata filtering."""
        
        # Generate query embedding (stub—replace with actual API call)
        query_embedding = await self._embed(query)
        
        # Build SQL with optional filters
        filter_clause = ""
        params: list[Any] = [query_embedding, top_k, tenant_id]
        
        if filters:
            conditions = []
            for key, value in filters.items():
                params.append(key)
                key_idx = len(params)
                params.append(value)
                conditions.append(f"metadata->>${key_idx}::text = ${len(params)}")
            filter_clause = "AND " + " AND ".join(conditions)
        
        # The caller's groups, from the verified session. Both tables need an
        # acl_groups text[] column. No groups, on the caller or the row: no match.
        # A user gets the whole parent, so give it only groups that may read all of it.
        params.append(acl_groups)
        filter_clause += f" AND acl_groups && ${len(params)}::text[]"
        
        sql = f"""
            SELECT 
                chunk_id, parent_id, content, embedding::real[] AS embedding,
                position, metadata
            FROM child_chunks
            WHERE tenant_id = $3 {filter_clause}
            ORDER BY embedding <=> $1::real[]::vector
            LIMIT $2
        """
        
        async with self.pool.acquire() as conn:
            rows = await conn.fetch(sql, *params)
        
        return [
            ChildChunk(
                chunk_id=row["chunk_id"],
                parent_id=row["parent_id"],
                content=row["content"],
                embedding=row["embedding"],
                position=row["position"],
                metadata=(json.loads(row["metadata"])  # str unless the pool has a jsonb codec
                          if isinstance(row["metadata"], str) else row["metadata"]),
            )
            for row in rows
        ]
    
    async def retrieve_with_parent_expansion(
        self,
        query: str,
        tenant_id: str,
        top_k: int = 5,
        filters: dict[str, str] | None = None,
        *,
        acl_groups: list[str],
    ) -> RetrievalContext:
        """Two-stage retrieval: chunks → parents."""
        start = datetime.now(UTC)
        
        # Stage 1: Retrieve child chunks
        chunks = await self.retrieve(
            query, tenant_id=tenant_id, top_k=top_k,
            filters=filters, acl_groups=acl_groups)
        
        # Stage 2: Fetch parent documents
        parent_ids = list(dict.fromkeys(chunk.parent_id for chunk in chunks))
        
        async with self.pool.acquire() as conn:
            rows = await conn.fetch(
                """
                SELECT document_id, content, summary, source_uri, ingested_at, chunk_ids
                FROM parent_documents
                WHERE document_id = ANY($1::text[]) AND tenant_id = $2
                    AND acl_groups && $3::text[]
                """,
                parent_ids,
                tenant_id,
                acl_groups,
            )
        
        # The rows come back in no fixed order: sort them by their best chunk
        rows = sorted(rows, key=lambda row: parent_ids.index(row["document_id"]))
        
        parents = [
            ParentDocument(
                document_id=row["document_id"],
                content=row["content"],
                summary=row["summary"],
                source_uri=row["source_uri"],
                ingested_at=row["ingested_at"],
                chunk_ids=row["chunk_ids"],
            )
            for row in rows
        ]
        
        latency_ms = int((datetime.now(UTC) - start).total_seconds() * 1000)
        total_tokens = sum(len(p.content.split()) for p in parents)  # Rough estimate
        
        return RetrievalContext(
            query=query,
            documents=parents,
            total_tokens=total_tokens,
            retrieval_latency_ms=latency_ms,
            strategy="dense_parent_child",
        )
    
    async def _embed(self, text: str) -> list[float]:
        # In 2026, we use Matryoshka-capable embeddings (e.g. text-embedding-3-large)
        # allowing us to truncate 3072 dims to 1536 or 768 for cost/performance.
        raise NotImplementedError(
            "Override _embed() and call the embedding model that built your index")
# --8<-- [end:lst-10.3]
