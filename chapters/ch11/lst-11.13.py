# --8<-- [start:lst-11.13]
# src/08_retrieval_topology/hot_buffer.py
from __future__ import annotations
import faiss
import numpy as np
from datetime import datetime, UTC, timedelta
import threading
import hashlib
import json

class HotBuffer:
    """In-memory vector index with automatic LRU eviction."""
    
    def __init__(
        self,
        dimension: int = 1536,
        max_size: int = 100_000,
        ttl_hours: int = 24,
    ):
        self.dimension = dimension
        self.max_size = max_size
        self.ttl = timedelta(hours=ttl_hours)
        
        # HNSW index (Hierarchical Navigable Small World)
        self.index = faiss.IndexHNSWFlat(dimension, 32)  # 32 = M parameter
        
        # Metadata storage: position i holds the event for index row i.
        # IndexHNSWFlat has no remove_ids, so every eviction rebuilds the index
        # from the kept events to keep the two aligned.
        self.events: list[EventSignal] = []
        
        # Deduplication cache (content hash -> event_id)
        self.seen_hashes: dict[str, str] = {}
        
        # Thread safety
        self.lock = threading.RLock()
    
    @staticmethod
    def _unit(rows: list[list[float]]) -> np.ndarray:
        """Unit-length rows: squared L2 is then 2 - 2*cosine."""
        m = np.asarray(rows, dtype=np.float32)
        norms = np.linalg.norm(m, axis=1, keepdims=True)
        return m / np.where(norms == 0, 1, norms)
    
    def add(self, event: EventSignal) -> bool:
        """
        Add a new event to the hot buffer.
        
        Returns:
            True if added, False if duplicate (idempotent)
        """
        if event.embedding is None:
            raise ValueError("Event must have a pre-computed embedding for hot buffer insertion.")
        
        with self.lock:
            # Deduplication check
            content_hash = event.content_hash()
            if content_hash in self.seen_hashes:
                return False  # Duplicate, skip
            
            # Evict stale events (older than TTL)
            self._evict_stale()

            # Full: drop the oldest tenth in one rebuild, so rebuilds stay rare
            if len(self.events) >= self.max_size:
                self._rebuild(self.events[max(1, self.max_size // 10):])
            
            # Add to HNSW index
            self.index.add(self._unit([event.embedding]))
            
            # Store metadata
            self.events.append(event)
            self.seen_hashes[content_hash] = event.event_id
            
            return True
    
    def search(
        self,
        query_embedding: list[float],
        top_k: int = 10,
        time_window_minutes: int | None = None,
    ) -> list[tuple[EventSignal, float]]:
        """Retrieve top-k events by similarity, optionally filtered by time."""
        with self.lock:
            if not self.events:
                return []
            query_vector = self._unit([query_embedding])
            
            # Stale events can sit in the index until the next rebuild
            now = datetime.now(UTC)
            cutoff_time = now - self.ttl
            if time_window_minutes:
                cutoff_time = max(
                    cutoff_time, now - timedelta(minutes=time_window_minutes))
            
            # Older events must not take the slots of events inside the window:
            # widen the search until it holds every one that belongs in the top k
            wanted = min(top_k, sum(e.timestamp >= cutoff_time for e in self.events))
            k = min(top_k * 2, len(self.events))
            results = []
            while len(results) < wanted:
                # HNSW search (returns distances and indices)
                distances, indices = self.index.search(query_vector, k)
                
                results = []
                for dist, idx in zip(distances[0], indices[0]):
                    if idx == -1:  # Faiss returns -1 for empty slots
                        continue
                    
                    event = self.events[idx]
                    
                    # Time filter
                    if event.timestamp < cutoff_time:
                        continue
                    
                    # Squared L2 on unit vectors to cosine, the cold tier's scale
                    similarity = 1 - dist / 2
                    results.append((event, min(max(float(similarity), 0.0), 1.0)))
                    
                    if len(results) >= top_k:
                        break
                
                if k == len(self.events):
                    break  # the whole buffer has been searched
                k = min(k * 2, len(self.events))
            
            return results
    
    def _evict_stale(self) -> None:
        """Drop events older than the TTL once they are a tenth of the buffer.

        Until then, search() skips them; batching keeps rebuilds rare.
        """
        cutoff = datetime.now(UTC) - self.ttl
        keep = [e for e in self.events if e.timestamp >= cutoff]
        stale = len(self.events) - len(keep)
        if stale and stale >= max(1, len(self.events) // 10):
            self._rebuild(keep)

    def _rebuild(self, keep: list[EventSignal]) -> None:
        """Build a fresh index from the kept events, in order."""
        kept = {e.content_hash() for e in keep}
        for e in self.events:
            if e.content_hash() not in kept:
                self.seen_hashes.pop(e.content_hash(), None)
        self.index = faiss.IndexHNSWFlat(self.dimension, 32)
        if keep:
            self.index.add(self._unit([e.embedding for e in keep]))
        self.events = list(keep)
# --8<-- [end:lst-11.13]
