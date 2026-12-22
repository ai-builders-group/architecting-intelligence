# Hybrid retrieval with context caching (lst-9.41)

Caches one shard's retrieved context by question, tenant, permissions, and shard, using distributed refresh locks and selectable stale or blocking behavior.

- **Chapter:** 09
- **Class:** Needs earlier listing lst-9.36
- **Needs:** Python 3.12+; the definitions from [lst-9.36](lst-9.36.md) and [lst-9.38](lst-9.38.md); the lock from [lst-9.37](lst-9.37.md); a retriever that accepts `filters`, such as [lst-10.3](lst-10.3.md)
- **File:** [chapters/ch09/lst-9.41.py](../chapters/ch09/lst-9.41.py)
