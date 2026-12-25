# Listing 10.1 — Persist and reload a development conversation
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 10, Section 10.3 Use Managed Sessions for Interaction Continuity

from databricks.sdk import WorkspaceClient
from databricks_agentkit import AgentKitClient

client = AgentKitClient(WorkspaceClient())
session_store = client.session_stores.create("claims-book-sessions")
session = session_store.add(
    actor_id="specialist-west", session_id="claims-demo-1001"
)
session.append_items([
    {"type": "message", "role": "user",
     "content": "Show the documentation review summary."}
])
resumed = session_store.get("claims-demo-1001")
history = [item.data for item in resumed.list_items(
    order_by="create_time asc"
)]
