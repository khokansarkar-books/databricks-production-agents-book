# Listing 12.3 — Validate the decision against the stored intent
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 12, Section 12.6 Lab Record a Bounded Approval Decision

def validate(row, actor, expected_revision, shown_hash,
             decision, now, current_policy):
    if row is None or row["tenant"] != actor.tenant:
        raise PermissionError("review unavailable")
    if "claims_reviewer" not in actor.roles:
        raise PermissionError("reviewer role required")
    if actor.subject == row["requester"]:
        raise PermissionError("separate reviewer required")
    stored = json.loads(row["intent_json"])
    if stored.get("tenant") != row["tenant"]:
        raise ValueError("inconsistent tenant")
    if stored.get("action") != "request_documents":
        raise ValueError("unsupported action")
    if digest(stored) != row["intent_hash"]:
        raise ValueError("stored intent changed")
    if shown_hash != row["intent_hash"]:
        raise ValueError("reviewed intent changed")
    if current_policy != row["policy"]:
        raise ValueError("policy changed")
    if now >= row["expires"]:
        raise ValueError("review expired")
    if row["status"] != "PENDING":
        raise ValueError("already resolved")
    if expected_revision != row["revision"]:
        raise ValueError("stale review page")
    if decision not in {"APPROVED", "REJECTED"}:
        raise ValueError("unsupported decision")
