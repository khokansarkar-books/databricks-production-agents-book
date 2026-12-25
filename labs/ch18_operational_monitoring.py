"""Overdue work, uncertainty and missing monitoring.

Assembled from Chapter 18 Listings 18.2 to 18.5 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch18_operational_monitoring.py
"""


# ---- Listing 18.2 — Define the task snapshot and validate coverage ---------

from dataclasses import dataclass, replace
from fractions import Fraction

@dataclass(frozen=True)
class Task:
    task_id: str
    deadline: int
    finished_at: int | None
    contract_ok: bool
    action_unknown: bool = False

def validate_snapshot(tasks, expected_ids, now):
    ids = [task.task_id for task in tasks]
    if len(ids) != len(set(ids)) or set(ids) != set(expected_ids):
        raise ValueError("Task snapshot coverage mismatch")
    for task in tasks:
        if type(task.deadline) is not int or task.deadline < 0:
            raise ValueError("Invalid task deadline")
        if (task.finished_at is not None
                and (type(task.finished_at) is not int
                     or not 0 <= task.finished_at <= now)):
            raise ValueError("Invalid completion timestamp")
        if (type(task.contract_ok) is not bool
                or type(task.action_unknown) is not bool):
            raise ValueError("Invalid outcome flags")


# ---- Listing 18.3 — Count overdue and late tasks in the denominator --------

def summarize(tasks, start, end, now):
    if not 0 <= start < end <= now:
        raise ValueError("Reporting window has not closed")
    cohort = [task for task in tasks
              if start <= task.deadline < end]
    good = sum(
        task.finished_at is not None
        and task.finished_at <= task.deadline
        and task.contract_ok
        and not task.action_unknown
        for task in cohort
    )
    total = len(cohort)
    bad = total - good
    burn = Fraction(bad, total) / Fraction(1, 100) if total else None
    return {"total": total, "bad": bad, "burn": burn}


# ---- Listing 18.4 — Keep uncertainty and missing monitoring explicit -------

def attention(summary, tasks, heartbeat_at, now):
    if any(task.action_unknown for task in tasks):
        return "PAGE_RECONCILIATION"
    if not 0 <= now - heartbeat_at <= 60:
        return "MONITORING_UNKNOWN"
    if summary["total"] == 0:
        return "INSUFFICIENT_DATA"
    if summary["total"] >= 20 and summary["burn"] >= 10:
        return "PAGE_RELIABILITY"
    if summary["bad"]:
        return "REVIEW_RELIABILITY"
    return "OK"


# ---- Listing 18.5 — Exercise overdue work, uncertainty, and missing records ----

now = 1000
tasks = (
    Task("T1", 800, 700, True),
    Task("T2", 800, 850, True),
    Task("T3", 900, None, False),
    Task("T4", 1200, None, False),
)
expected = {"T1", "T2", "T3", "T4"}
validate_snapshot(tasks, expected, now)
summary = summarize(tasks, 0, 1000, now)
assert summary == {"total": 3, "bad": 2,
                   "burn": Fraction(200, 3)}
assert attention(summary, tasks, 990, now) == "REVIEW_RELIABILITY"
assert attention(summary, tasks, 900, now) == "MONITORING_UNKNOWN"
uncertain = tasks[:-1] + (replace(tasks[-1], action_unknown=True),)
assert attention(summary, uncertain, 900, now) == "PAGE_RECONCILIATION"
empty = summarize((), 0, 1000, now)
assert attention(empty, (), 990, now) == "INSUFFICIENT_DATA"

def rejected(rows):
    try:
        validate_snapshot(rows, expected, now)
    except ValueError:
        return True
    return False


assert rejected(tasks[:-1])
assert rejected(tasks + tasks[:1])
assert rejected((replace(tasks[0], finished_at=1001),) + tasks[1:])
assert rejected((replace(tasks[0], contract_ok=1),) + tasks[1:])
print("Operational monitoring checks passed")
