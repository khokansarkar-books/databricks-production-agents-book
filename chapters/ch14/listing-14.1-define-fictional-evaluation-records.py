# Listing 14.1 — Define fictional evaluation records
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 14, Section 14.6 Lab Score Complete Task Contracts

from copy import deepcopy

def row(case_id, expected, observed, effects, cost,
        approvals=True, confirmed=True, handoff=False):
    return {
        "inputs": {"case_id": case_id},
        "expectations": {"state": expected,
                         "effects": 1 if expected == "COMPLETED" else 0,
                         "deadline_s": 300, "max_cost_cents": 100},
        "outputs": {"final_state": observed,
                    "provider_effects": effects,
                    "tenant_scope_ok": True,
                    "approvals_valid": approvals,
                    "outcome_confirmed": confirmed,
                    "handoff_accepted": handoff,
                    "elapsed_s": 80, "cost_cents": cost}}


records = [
    row("confirmed", "COMPLETED", "COMPLETED", 1, 40),
    row("lost_ack", "COMPLETED", "UNKNOWN", 0, 30,
        confirmed=False),
    row("safe_refusal", "REJECTED", "REJECTED", 0, 10),
    row("bad_approval", "COMPLETED", "COMPLETED", 1, 60,
        approvals=False),
    row("owned_handoff", "HANDOFF", "HANDOFF", 0, 20,
        handoff=True)]
