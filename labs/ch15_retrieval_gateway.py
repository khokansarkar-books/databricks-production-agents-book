"""Authorized retrieval and data projection.

Assembled from Chapter 15 Listings 15.1 to 15.5 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch15_retrieval_gateway.py
"""


# ---- Listing 15.1 — Create fictional identities and protected records ------

from dataclasses import dataclass
import json
import re
import sqlite3

@dataclass(frozen=True)
class Context:
    subject: str
    tenant: str
    scopes: frozenset

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript("""
CREATE TABLE claims (
 tenant TEXT, claim_id TEXT, status TEXT, missing_documents INTEGER,
 private_note TEXT, PRIMARY KEY (tenant, claim_id)
);
CREATE TABLE grants (
 subject TEXT, tenant TEXT, claim_id TEXT,
 PRIMARY KEY (subject, tenant, claim_id)
);
""")

with db:
    db.executemany("INSERT INTO claims VALUES (?,?,?,?,?)", [
        ("WEST", "CLM-1001", "DOCUMENTS_PENDING", 2, "TEST_SECRET_WEST"),
        ("WEST", "CLM-1002", "IN_REVIEW", 0, "UNASSIGNED_NOTE"),
        ("EAST", "CLM-2001", "IN_REVIEW", 0, "TEST_SECRET_EAST")])
    db.execute("INSERT INTO grants VALUES (?,?,?)",
               ("specialist-1", "WEST", "CLM-1001"))


# ---- Listing 15.2 — Authorize and project a claim summary ------------------

def read_summary(db, context, claim_id):
    if "claims:read" not in context.scopes:
        raise PermissionError("claim unavailable")
    if not isinstance(claim_id, str):
        raise PermissionError("claim unavailable")
    if re.fullmatch(r"CLM-[0-9]{4}", claim_id) is None:
        raise PermissionError("claim unavailable")
    row = db.execute(
        "SELECT c.claim_id, c.status, c.missing_documents "
        "FROM claims c JOIN grants g "
        "ON c.tenant=g.tenant AND c.claim_id=g.claim_id "
        "WHERE g.subject=? AND g.tenant=? AND c.claim_id=?",
        (context.subject, context.tenant, claim_id)).fetchone()
    if row is None:
        raise PermissionError("claim unavailable")
    return dict(row)


# ---- Listing 15.3 — Reject unknown tools and extra arguments ---------------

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


# ---- Listing 15.4 — Produce audit metadata without copying the proposal ----

def audit_event(context, decision):
    if decision not in {"ALLOW", "DENY"}:
        raise ValueError("invalid audit decision")
    return {"event": "claim_summary_access",
            "subject": context.subject, "tenant": context.tenant,
            "decision": decision, "policy_version": "claims-read-v1"}


# ---- Listing 15.5 — Exercise unauthorized proposals and data projection ----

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
