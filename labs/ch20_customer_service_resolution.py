"""Project Three: customer-service resolution agent.

Assembled from Chapter 20 Listings 20.1 to 20.6 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch20_customer_service_resolution.py
"""


# ---- Listing 20.1 — Define trusted case evidence and policy ----------------

from dataclasses import dataclass, replace
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sqlite3

@dataclass(frozen=True)
class Case:
    tenant: str
    customer: str
    payment: str
    cents: int
    duplicate: bool
    evidence: str

POLICY = "service-refunds-v3"
CASES = {
    "CS-3001": Case("WEST", "C-3001", "PAY-3001",
                    2499, True, "billing-v7"),
    "CS-3002": Case("WEST", "C-3001", "PAY-3002",
                    8999, True, "billing-v4"),
    "CS-3003": Case("WEST", "C-3001", "PAY-3003",
                    1999, False, "billing-v2"),
}

def fingerprint(value):
    text = json.dumps(value, sort_keys=True, separators=(",", ":"))
    return sha256(text.encode()).hexdigest()


# ---- Listing 20.2 — Validate a candidate and reconstruct its authority -----

def prepare(context, proposal):
    if not isinstance(proposal, dict) or set(proposal) != {
            "case_id", "refund_cents"}:
        return "INVALID_PROPOSAL", None
    case_id, amount = proposal["case_id"], proposal["refund_cents"]
    if (not isinstance(case_id, str) or type(amount) is not int
            or amount <= 0):
        return "INVALID_PROPOSAL", None
    case = CASES.get(case_id)
    if case is None or context != (case.tenant, case.customer):
        return "NOT_AVAILABLE", None
    if not case.duplicate:
        return "HANDOFF_EVIDENCE", None
    if amount != case.cents:
        return "AMOUNT_MISMATCH", None
    body = {"case_id": case_id, "tenant": case.tenant,
            "customer": case.customer, "payment": case.payment,
            "cents": amount, "currency": "USD", "policy": POLICY,
            "evidence": case.evidence}
    key = fingerprint([case.tenant, case.payment, "duplicate_capture"])
    intent = {"key": key, "digest": fingerprint(body), "body": body}
    return ("AUTO_ELIGIBLE" if amount <= 2500
            else "NEEDS_APPROVAL"), intent


# ---- Listing 20.3 — Simulate an independently committed payment action -----

class Payments:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS balances "
                        "(payment TEXT PRIMARY KEY, remaining INTEGER)")
        self.db.execute("CREATE TABLE IF NOT EXISTS refunds "
                        "(key TEXT PRIMARY KEY, digest TEXT, receipt TEXT)")
        with self.db:
            for case in CASES.values():
                self.db.execute("INSERT OR IGNORE INTO balances VALUES (?,?)",
                                (case.payment, case.cents))

    def lookup(self, intent):
        row = self.db.execute("SELECT digest,receipt FROM refunds WHERE key=?",
                              (intent["key"],)).fetchone()
        if row and row[0] != intent["digest"]:
            raise ValueError("Provider intent conflict")
        return row[1] if row else None

    def refund(self, intent, lose_ack=False):
        body = intent["body"]
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            prior = self.lookup(intent)
            if prior:
                return prior
            changed = self.db.execute(
                "UPDATE balances SET remaining=remaining-? "
                "WHERE payment=? AND remaining>=?",
                (body["cents"], body["payment"], body["cents"]))
            if changed.rowcount != 1:
                raise ValueError("Insufficient refundable balance")
            receipt = "RF-" + intent["key"][:12]
            self.db.execute("INSERT INTO refunds VALUES (?,?,?)",
                            (intent["key"], intent["digest"], receipt))
        if lose_ack:
            raise TimeoutError("Acknowledgment lost after commit")
        return receipt


# ---- Listing 20.4 — Persist intent before dispatch and avoid automatic resubmission ----

def open_ledger(path):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS actions "
               "(key TEXT PRIMARY KEY, digest TEXT, status TEXT, receipt TEXT)")
    db.commit()
    return db

def record(db, key, status, receipt=None):
    with db:
        db.execute("UPDATE actions SET status=?,receipt=? WHERE key=?",
                   (status, receipt, key))

def submit_auto(db, provider, context, proposal, lose_ack=False):
    route, intent = prepare(context, proposal)
    if route != "AUTO_ELIGIBLE":
        return route, None
    with db:
        db.execute("BEGIN IMMEDIATE")
        prior = db.execute("SELECT digest,status,receipt FROM actions WHERE key=?",
                           (intent["key"],)).fetchone()
        if prior:
            if prior[0] != intent["digest"]:
                return "INTENT_CONFLICT", None
            return prior[1], prior[2]
        db.execute("INSERT INTO actions VALUES (?,?,?,NULL)",
                   (intent["key"], intent["digest"], "SUBMITTING"))
    try:
        receipt = provider.refund(intent, lose_ack=lose_ack)
    except Exception:
        record(db, intent["key"], "UNKNOWN")
        return "UNKNOWN", None
    record(db, intent["key"], "CONFIRMED", receipt)
    return "CONFIRMED", receipt


# ---- Listing 20.5 — Reconcile without creating a new payment request -------

def reconcile(db, provider, context, proposal):
    route, intent = prepare(context, proposal)
    if route != "AUTO_ELIGIBLE":
        return route, None
    prior = db.execute("SELECT digest FROM actions WHERE key=?",
                       (intent["key"],)).fetchone()
    if not prior or prior[0] != intent["digest"]:
        return "INTENT_CONFLICT", None
    receipt = provider.lookup(intent)
    if receipt is None:
        return "UNKNOWN", None
    record(db, intent["key"], "CONFIRMED", receipt)
    return "CONFIRMED", receipt


# ---- Listing 20.6 — Test a lost acknowledgment and reopen both databases ----

context = ("WEST", "C-3001")
proposal = {"case_id": "CS-3001", "refund_cents": 2499}

with TemporaryDirectory() as directory:
    root = Path(directory)
    ledger_path, payment_path = root / "actions.db", root / "payments.db"
    db, provider = open_ledger(ledger_path), Payments(payment_path)
    assert submit_auto(db, provider, ("EAST", "C-3001"), proposal)[0] == "NOT_AVAILABLE"
    large = {"case_id": "CS-3002", "refund_cents": 8999}
    assert submit_auto(db, provider, context, large)[0] == "NEEDS_APPROVAL"
    assert prepare(context, {**proposal, "refund_cents": 1})[0] == "AMOUNT_MISMATCH"
    assert prepare(context, {**proposal, "refund_cents": True})[0] == "INVALID_PROPOSAL"
    assert prepare(context, {**proposal, "payment": "other"})[0] == "INVALID_PROPOSAL"
    assert submit_auto(db, provider, context, proposal, True) == ("UNKNOWN", None)
    assert submit_auto(db, provider, context, proposal) == ("UNKNOWN", None)
    db.close()
    provider.db.close()
    db, provider = open_ledger(ledger_path), Payments(payment_path)
    state, receipt = reconcile(db, provider, context, proposal)
    assert state == "CONFIRMED" and receipt.startswith("RF-")
    assert submit_auto(db, provider, context, proposal) == (state, receipt)
    assert provider.db.execute("SELECT COUNT(*) FROM refunds").fetchone()[0] == 1
    remaining = provider.db.execute(
        "SELECT remaining FROM balances WHERE payment='PAY-3001'").fetchone()[0]
    assert remaining == 0
    db.close()
    provider.db.close()

print("Customer-service resolution checks passed")
