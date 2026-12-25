"""File-backed checkpoints with conditional updates.

Assembled from Chapter 10 Listings 10.3 to 10.6 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch10_durable_checkpoints.py
"""


# ---- Listing 10.3 — Define a file-backed checkpoint store ------------------

import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

@dataclass(frozen=True)
class Scope:
    tenant_id: str
    owner_id: str

def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("""
        CREATE TABLE IF NOT EXISTS run_state (
            tenant_id TEXT NOT NULL,
            run_id TEXT NOT NULL,
            owner_id TEXT NOT NULL,
            session_id TEXT NOT NULL,
            schema_version INTEGER NOT NULL,
            revision INTEGER NOT NULL,
            phase TEXT NOT NULL,
            intent_json TEXT NOT NULL,
            PRIMARY KEY (tenant_id, run_id)
        )
    """)
    db.commit()
    return db


# ---- Listing 10.4 — Create and load a scoped checkpoint --------------------

def create_run(db, scope, run_id, session_id, intent):
    with db:
        db.execute("""
            INSERT INTO run_state VALUES (?, ?, ?, ?, 1, 0, ?, ?)
        """, (
            scope.tenant_id, run_id, scope.owner_id, session_id,
            "AWAITING_REVIEW", json.dumps(intent, sort_keys=True),
        ))

def load_run(db, scope, run_id):
    row = db.execute("""
        SELECT * FROM run_state
        WHERE tenant_id = ? AND owner_id = ? AND run_id = ?
    """, (scope.tenant_id, scope.owner_id, run_id)).fetchone()
    if row is None:
        return None
    if row["schema_version"] != 1:
        raise ValueError("Unsupported checkpoint schema")
    result = dict(row)
    result["intent"] = json.loads(result.pop("intent_json"))
    return result


# ---- Listing 10.5 — Advance with a conditional update ----------------------

TRANSITIONS = {
    "AWAITING_REVIEW": {"APPROVED", "REJECTED"},
    "APPROVED": {"SUBMITTING"},
    "SUBMITTING": {"UNKNOWN", "ACCEPTED", "REJECTED"},
    "UNKNOWN": {"ACCEPTED", "REJECTED"},
}

def advance(db, scope, run_id, revision, phase, next_phase):
    if next_phase not in TRANSITIONS.get(phase, set()):
        raise ValueError("Invalid transition")
    with db:
        changed = db.execute("""
            UPDATE run_state
            SET phase = ?, revision = revision + 1
            WHERE tenant_id = ? AND owner_id = ? AND run_id = ?
              AND schema_version = 1 AND revision = ? AND phase = ?
        """, (
            next_phase, scope.tenant_id, scope.owner_id,
            run_id, revision, phase,
        )).rowcount
        if changed != 1:
            raise RuntimeError("Checkpoint conflict or unavailable run")

def recovery_step(record):
    return {
        "AWAITING_REVIEW": "WAIT_FOR_REVIEW",
        "APPROVED": "REVALIDATE_BEFORE_EXECUTION",
        "SUBMITTING": "RECONCILE_ACTION",
        "UNKNOWN": "RECONCILE_ACTION",
        "ACCEPTED": "LOAD_VERIFIED_RECEIPT",
        "REJECTED": "RETURN_REJECTION",
    }[record["phase"]]


# ---- Listing 10.6 — Reopen the database and reject a stale update ----------

temporary = TemporaryDirectory()
path = Path(temporary.name) / "claims-state.sqlite"
scope = Scope("TENANT-A", "specialist-west")
first = connect(path)
create_run(first, scope, "RUN-1001", "SESSION-1001", {
    "action_id": "ACT-1001", "command_fingerprint": "fixture-hash"
})
first.close()

first, second = connect(path), connect(path)
a = load_run(first, scope, "RUN-1001")
b = load_run(second, scope, "RUN-1001")
assert a["intent"]["action_id"] == "ACT-1001"
assert recovery_step(a) == "WAIT_FOR_REVIEW"
advance(first, scope, "RUN-1001", a["revision"], a["phase"], "APPROVED")
try:
    advance(second, scope, "RUN-1001", b["revision"],
            b["phase"], "APPROVED")
    raise AssertionError("A stale write was accepted")
except RuntimeError:
    pass
current = load_run(first, scope, "RUN-1001")
advance(first, scope, "RUN-1001", current["revision"],
        current["phase"], "SUBMITTING")
first.close()
first = connect(path)
assert recovery_step(load_run(first, scope, "RUN-1001")) == "RECONCILE_ACTION"
assert load_run(first, Scope("TENANT-B", scope.owner_id), "RUN-1001") is None
first.close()
second.close()
temporary.cleanup()

print("File-backed checkpoints with conditional updates: checks passed")
