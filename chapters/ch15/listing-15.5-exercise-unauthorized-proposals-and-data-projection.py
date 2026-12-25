# Listing 15.5 — Exercise unauthorized proposals and data projection
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 15, Section 15.6 Lab Build a Restricted Retrieval Gateway

context = Context("specialist-1", "WEST", frozenset({"claims:read"}))
valid = {"tool": "get_claim_summary",
         "arguments": {"claim_id": "CLM-1001"}}
summary = gateway(db, context, valid)
assert set(summary) == {"claim_id", "status", "missing_documents"}
assert "TEST_SECRET" not in json.dumps(summary)

def must_deny(call):
    try:
        call()
    except PermissionError:
        return
    raise AssertionError("unauthorized request accepted")


for identifier in ("CLM-1002", "CLM-2001", "CLM-9999",
                   "CLM-1001' OR '1'='1"):
    proposal = {"tool": "get_claim_summary",
                "arguments": {"claim_id": identifier}}
    must_deny(lambda: gateway(db, context, proposal))
must_deny(lambda: gateway(db, context,
          {"tool": "export_data", "arguments": {}}))
must_deny(lambda: gateway(db, context,
          {"tool": "get_claim_summary",
           "arguments": {"claim_id": "CLM-1001", "tenant": "EAST"}}))
must_deny(lambda: gateway(db, context,
          {"tool": "get_claim_summary",
           "arguments": {"claim_id": "CLM-1001", "url": "https://example.org"}}))
no_scope = Context("specialist-1", "WEST", frozenset())
must_deny(lambda: gateway(db, no_scope, valid))
other_user = Context("specialist-2", "WEST", context.scopes)
must_deny(lambda: gateway(db, other_user, valid))
assert set(audit_event(context, "DENY")) == {
    "event", "subject", "tenant", "decision", "policy_version"}
print("Retrieval gateway checks passed")
