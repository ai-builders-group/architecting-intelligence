# --8<-- [start:lst-9.12]
# path/to/migration.py
from typing import List

async def blue_green_migration(
    corpus_uris: List[str],
    new_embedding_model: str,
    new_chunking_strategy: str,
    parser_version_lock: str  # Blue's version; the lockfile pins it
):
    """Re-index into Green with Blue's parser version, then check metric parity."""
    
    # Step 1: Create Green index
    green_index = create_new_index(f"corpus_green_{new_embedding_model}")
    
    # Step 2: Re-ingest raw documents with LOCKED parser version
    for uri in corpus_uris:
        raw_doc = fetch_raw_document(uri)
        
        # Ensure parser version matches Blue for validation
        chunks = chunk_document(
            raw_doc, 
            strategy=new_chunking_strategy,
            parser_version=parser_version_lock
        )
        
        embeddings = embed_chunks(chunks, model=new_embedding_model)
        await green_index.upsert(chunks, embeddings)
    
    # Step 3: Dual-read validation (query both, compare results)
    labelled_queries = load_golden_set()
    if not labelled_queries:
        raise RuntimeError("No labelled queries: parity unproven")
    for query in labelled_queries:
        blue_results = await blue_index.search(query)
        green_results = await green_index.search(query)
        
        # Verify precision/recall parity
        for metric in (precision, recall):
            if not metric(green_results) >= 0.95 * metric(blue_results):
                raise RuntimeError("Green index failed parity")
    # Cutover, dual writes and Blue's retirement: Chapter 11.5
# --8<-- [end:lst-9.12]
