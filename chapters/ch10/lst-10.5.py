# --8<-- [start:lst-10.5]
class NoRelevantDocumentsError(Exception):
    """Raised when grading filters out every retrieved document."""


async def corrective_rag_pipeline(
    query: str,
    retriever: DenseRetriever,
    relevance_threshold: float = 0.7,
    *,
    tenant_id: str,
    acl_groups: list[str],
) -> RetrievalContext:
    """CRAG: Grade → Filter → (Optional Fallback)."""
    
    if not isinstance(tenant_id, str) or not tenant_id:
        raise ValueError("tenant_id must be a non-empty string")
    
    # Stage 1: Retrieve
    context = await retriever.retrieve_with_parent_expansion(
        query, tenant_id=tenant_id, top_k=10, acl_groups=acl_groups)
    
    # Stage 2: Grade each document
    grading_tasks = [
        grade_retrieval(query, doc.content) for doc in context.documents
    ]
    grades = await asyncio.gather(*grading_tasks)
    
    # Stage 3: Filter
    filtered_docs = [
        doc
        for doc, grade in zip(context.documents, grades)
        if (grade.grade == RelevanceGrade.RELEVANT
                and grade.confidence >= relevance_threshold)
    ]
    
    # Stage 4: No relevant docs -> fail loudly (or, if the tenant
    # opted in, call a web-search fallback)
    if not filtered_docs:
        # No query text: traces and logs record exception messages
        raise NoRelevantDocumentsError(
            f"None of {len(grades)} documents passed the grading")
    
    return RetrievalContext(
        query=query,
        documents=filtered_docs,
        # Rough estimate: whitespace word count, not tokenizer tokens
        total_tokens=sum(len(d.content.split()) for d in filtered_docs),
        retrieval_latency_ms=context.retrieval_latency_ms,
        strategy="crag_filtered",
    )
# --8<-- [end:lst-10.5]
