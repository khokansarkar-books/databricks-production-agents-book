"""Human approval ledger with audit events.

Assembled from Chapter 12 Listings 12.1 to 12.5 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch12_approval_ledger.py
"""


# ---- Listing 12.1 — Define a trusted actor and intent digest ---------------

from dataclasses import dataclass
from hashlib import sha256
import json
import sqlite3
from uuid import uuid4

@dataclass(frozen=True)
class Actor:
    subject: str
    tenant: str
    roles: frozenset

def encode(intent):
    return json.dumps(intent, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)

def digest(intent):
    return sha256(encode(intent).encode("utf-8")).hexdigest()


# ---- Listing 12.2 — Create a local decision ledger -------------------------

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript("""
CREATE TABLE reviews (
  id TEXT PRIMARY KEY, tenant TEXT NOT NULL,
  requester TEXT NOT NULL, intent_json TEXT NOT NULL,
  intent_hash TEXT NOT NULL, policy TEXT NOT NULL,
  expires INTEGER NOT NULL, revision INTEGER NOT NULL,
  status TEXT NOT NULL, reviewer TEXT, decision_id TEXT
);
CREATE TABLE audit (
  decision_id TEXT PRIMARY KEY, review_id TEXT NOT NULL,
  actor TEXT NOT NULL, decision TEXT NOT NULL,
  decided_at INTEGER NOT NULL, reason TEXT NOT NULL
);
""")
intent = {"tenant": "WEST", "claim": "CLM-1001",
          "action": "request_documents", "version": 1,
          "contact_ref": "portal-contact-1",
          "message": "Please upload the listed repair documents.",
          "document_types": ["repair_estimate"]}
with db:
    db.execute("INSERT INTO reviews VALUES "
               "(?,?,?,?,?,?,?,?,?,?,?)",
               ("review-1", "WEST", "requester-1", encode(intent),
                digest(intent), "claims-v1", 100, 0,
                "PENDING", None, None))


# ---- Listing 12.3 — Validate the decision against the stored intent --------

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


# ---- Listing 12.4 — Commit the decision and audit event together -----------

def record(db, actor, expected_revision, shown_hash,
           decision, now, current_policy, reason):
    if not reason.strip():
        raise ValueError("decision reason required")
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT * FROM reviews WHERE id=?",
                         ("review-1",)).fetchone()
        validate(row, actor, expected_revision, shown_hash,
                 decision, now, current_policy)
        decision_id = str(uuid4())
        result = db.execute(
            "UPDATE reviews SET status=?, reviewer=?, "
            "decision_id=?, revision=revision+1 "
            "WHERE id=? AND revision=? AND status='PENDING'",
            (decision, actor.subject, decision_id,
             row["id"], expected_revision))
        if result.rowcount != 1:
            raise ValueError("concurrent decision")
        db.execute("INSERT INTO audit VALUES (?,?,?,?,?,?)",
                   (decision_id, row["id"], actor.subject,
                    decision, now, reason))
    return decision_id


# ---- Listing 12.5 — Exercise unsafe requests and a valid decision ----------

reviewer = Actor("reviewer-1", "WEST",
                 frozenset({"claims_reviewer"}))
shown = digest(intent)

def attempt(actor=reviewer, revision=0, shown_hash=shown,
            now=10, policy="claims-v1", decision="APPROVED"):
    return record(db, actor, revision, shown_hash,
                  decision, now, policy, "Evidence reviewed")

def must_reject(call):
    try:
        call()
    except (ValueError, PermissionError):
        return
    raise AssertionError("unsafe decision accepted")


must_reject(lambda: attempt(Actor("requester-1", "WEST",
                           frozenset({"claims_reviewer"}))))
must_reject(lambda: attempt(Actor("other", "EAST",
                           frozenset({"claims_reviewer"}))))
must_reject(lambda: attempt(Actor("reader", "WEST", frozenset())))
must_reject(lambda: attempt(revision=1))
must_reject(lambda: attempt(shown_hash="different"))
must_reject(lambda: attempt(now=100))
must_reject(lambda: attempt(policy="claims-v2"))
must_reject(lambda: attempt(decision="SEND_NOW"))
assert db.execute("SELECT count(*) FROM audit").fetchone()[0] == 0
accepted = attempt()
must_reject(lambda: attempt())
assert db.execute("SELECT count(*) FROM audit").fetchone()[0] == 1
row = db.execute("SELECT * FROM reviews").fetchone()
assert row["status"] == "APPROVED" and row["revision"] == 1
assert row["decision_id"] == accepted
print("Approval ledger checks passed")
