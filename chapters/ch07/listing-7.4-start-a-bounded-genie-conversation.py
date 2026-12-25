# Listing 7.4 — Start a bounded Genie conversation
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 7, Section 7.7 Integrate Genie as an Analytical Tool

import os
from datetime import timedelta
from databricks.sdk import WorkspaceClient

workspace = WorkspaceClient()
message = workspace.genie.start_conversation_and_wait(
    space_id=os.environ["GENIE_SPACE_ID"],
    content=(
        "For the 2026-10-30 snapshot, report by region "
        "open claims, known due dates, overdue claims, "
        "missing due dates, and overdue percentage "
        "among open claims with known due dates."
    ),
    timeout=timedelta(seconds=60),
)
