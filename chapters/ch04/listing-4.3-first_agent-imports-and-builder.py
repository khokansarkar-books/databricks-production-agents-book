# Listing 4.3 — first_agent.py imports and builder
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 4, Section 4.7 Assemble the First Custom Agent

import argparse

import mlflow
from databricks.sdk import WorkspaceClient
from databricks_langchain import ChatDatabricks
from langchain.agents import create_agent

from claims_data import inspect_claim

INSTRUCTIONS = """
You are a read-only assistant for synthetic claims.
For a claim question, use inspect_claim before stating facts.
If no claim ID is supplied, ask for it; do not guess an ID.
Explain missing documents using the tool result only.
Include its evidence_ref when a record is available.
For invalid or unavailable records, report that limitation.
Never claim to approve, pay, update, or contact anyone.
Ready for review means a specialist must still review it.
"""


def build_agent(model):
    return create_agent(
        model=model,
        tools=[inspect_claim],
        system_prompt=INSTRUCTIONS,
    )
