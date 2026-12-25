# Listing 6.3 — Query an existing development index
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 6, Section 6.5 Choose a Retrieval Strategy for the Question

from databricks.ai_search.client import AISearchClient

client = AISearchClient()
index = client.get_index(
    index_name="book_agent_dev.claims_lab.policy_index"
)
results = index.similarity_search(
    query_text="When is a repair estimate required?",
    columns=[
        "evidence_id", "chunk_to_retrieve",
        "source_uri", "source_sha256", "pages"
    ],
    query_type="hybrid",
    num_results=5,
)
