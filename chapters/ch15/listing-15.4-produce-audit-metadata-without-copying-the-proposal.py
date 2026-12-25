# Listing 15.4 — Produce audit metadata without copying the proposal
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 15, Section 15.6 Lab Build a Restricted Retrieval Gateway

def audit_event(context, decision):
    if decision not in {"ALLOW", "DENY"}:
        raise ValueError("invalid audit decision")
    return {"event": "claim_summary_access",
            "subject": context.subject, "tenant": context.tenant,
            "decision": decision, "policy_version": "claims-read-v1"}
