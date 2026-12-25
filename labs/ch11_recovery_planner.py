"""Restart decisions and bounded retries.

Assembled from Chapter 11 Listings 11.1 to 11.4 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch11_recovery_planner.py
"""


# ---- Listing 11.1 — Define the checkpoint and decision types ---------------

from dataclasses import asdict, dataclass
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import random

@dataclass(frozen=True)
class Checkpoint:
    operation_id: str
    status: str = "READY"
    attempts: int = 0
    next_at: int = 0
    deadline: int = 100
    cancel_requested: bool = False

@dataclass(frozen=True)
class Decision:
    action: str
    reason: str


# ---- Listing 11.2 — Select one allowed next action -------------------------

TERMINAL = {"COMPLETED", "CANCELLED", "REJECTED"}

def decide(cp, now):
    if cp.status in TERMINAL:
        return Decision("STOP", "terminal")
    if cp.status in {"SUBMITTING", "UNKNOWN"}:
        return Decision("RECONCILE", "outcome uncertain")
    if cp.status == "WAITING_EXTERNAL":
        return Decision("OBSERVE", "provider owns work")
    if cp.status == "WAITING_REVIEW":
        return Decision("REVIEW", "human decision needed")
    if cp.status not in {"READY", "WAITING_RETRY"}:
        return Decision("REVIEW", "unrecognized state")
    if cp.cancel_requested:
        return Decision("CANCEL_LOCAL", "no action in flight")
    if now >= cp.deadline:
        return Decision("REVIEW", "automatic deadline reached")
    if cp.attempts >= 3:
        return Decision("REVIEW", "attempt budget exhausted")
    if now < cp.next_at:
        return Decision("WAIT", "not due")
    return Decision("RUN", "eligible")


# ---- Listing 11.3 — Compute a bounded retry time ---------------------------

def retry_at(now, failed_attempt, deadline, rng,
             retry_after=None):
    if failed_attempt not in (1, 2):
        return None
    ceiling = min(8, 2 ** (failed_attempt - 1))
    delay = rng.uniform(0, ceiling)
    if retry_after is not None:
        if retry_after < 0:
            raise ValueError("negative server delay")
        delay = max(delay, retry_after)
    due = now + max(1, int(delay + 0.999999))
    return due if due < deadline else None


# ---- Listing 11.4 — Test restart decisions and retry limits ----------------

rng = random.Random(7)
assert decide(Checkpoint("op-1"), 0).action == "RUN"
assert retry_at(10, 3, 100, rng) is None
assert retry_at(10, 1, 20, rng, 30) is None
assert retry_at(10, 1, 100, rng, 12) >= 22

with TemporaryDirectory() as directory:
    path = Path(directory) / "checkpoint.json"
    cp = Checkpoint("op-1", "UNKNOWN", attempts=1,
                    deadline=20, cancel_requested=True)
    path.write_text(json.dumps(asdict(cp)), encoding="utf-8")
    saved = json.loads(path.read_text(encoding="utf-8"))
    resumed = Checkpoint(**saved)
    assert decide(resumed, 30).action == "RECONCILE"

assert decide(Checkpoint("op-2", attempts=3), 0).action == "REVIEW"
assert decide(Checkpoint("op-3", next_at=50), 10).action == "WAIT"
assert decide(Checkpoint("op-4", cancel_requested=True), 0).action == "CANCEL_LOCAL"
assert decide(Checkpoint("op-5", "WAITING_EXTERNAL"), 0).action == "OBSERVE"
assert decide(Checkpoint("op-6", "COMPLETED"), 0).action == "STOP"
print("Recovery planner checks passed")
