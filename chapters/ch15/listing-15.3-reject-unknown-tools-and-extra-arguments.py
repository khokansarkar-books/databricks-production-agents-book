# Listing 15.3 — Reject unknown tools and extra arguments
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 15, Section 15.6 Lab Build a Restricted Retrieval Gateway

def gateway(db, context, proposal):
    if type(proposal) is not dict:
        raise PermissionError("invalid tool proposal")
    if set(proposal) != {"tool", "arguments"}:
        raise PermissionError("invalid tool proposal")
    if proposal["tool"] != "get_claim_summary":
        raise PermissionError("tool unavailable")
    arguments = proposal["arguments"]
    if type(arguments) is not dict or set(arguments) != {"claim_id"}:
        raise PermissionError("invalid tool arguments")
    return read_summary(db, context, arguments["claim_id"])
