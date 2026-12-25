# Listing 10.2 — Save and recall an explicit preference
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 10, Section 10.4 Promote Selected Information into Long-Term Memory

memory_store = client.memory_stores.create("claims-book-memory")
memory_store.add(
    actor_id="specialist-west",
    path="/preferences/review-summary.md",
    content="Prefers concise summaries with source timestamps.",
    description="Explicit preference for review summary format",
)
memories = memory_store.search(
    actor_id="specialist-west",
    query="preferred review summary format", limit=5,
)
