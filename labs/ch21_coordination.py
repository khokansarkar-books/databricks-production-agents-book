"""Multi-agent plan validation and conservative joins.

Assembled from Chapter 21 Listings 21.1 to 21.5 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch21_coordination.py
"""


# ---- Listing 21.1 — Pin the task and contribution contracts ----------------

from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Task:
    task_id: str
    tenant: str
    deadline: int
    budget_cents: int
    scopes: frozenset[str]

@dataclass(frozen=True)
class Contribution:
    task_id: str
    tenant: str
    specialist: str
    evidence: str
    supports: bool

EXPECTED = {
    "billing": ("billing-v7", "billing.read", 40),
    "policy": ("service-refunds-v3", "policy.read", 30),
}


# ---- Listing 21.2 — Validate the plan before dispatch ----------------------

def plan(task, now):
    if now >= task.deadline:
        raise ValueError("deadline expired")
    required = {item[1] for item in EXPECTED.values()}
    if not required.issubset(task.scopes):
        raise ValueError("missing read permission")
    reserved = sum(item[2] for item in EXPECTED.values())
    if reserved > task.budget_cents:
        raise ValueError("insufficient budget")
    return {
        name: {"scope": scope, "cap_cents": cap}
        for name, (_, scope, cap) in EXPECTED.items()
    }


# ---- Listing 21.3 — Join results conservatively ----------------------------

def join(task, results, now):
    if now >= task.deadline:
        return "EXPIRED"
    seen = {}
    for result in results:
        if not isinstance(result, Contribution):
            return "INVALID_RESULT"
        if (result.task_id, result.tenant) != (
            task.task_id, task.tenant
        ):
            return "INVALID_RESULT"
        expected = EXPECTED.get(result.specialist)
        if expected is None or result.evidence != expected[0]:
            return "INVALID_RESULT"
        if type(result.supports) is not bool:
            return "INVALID_RESULT"
        prior = seen.get(result.specialist)
        if prior is not None and prior != result:
            return "REVIEW_CONFLICT"
        seen[result.specialist] = result
    if set(seen) != set(EXPECTED):
        return "INCOMPLETE"
    if not all(result.supports for result in seen.values()):
        return "REVIEW_REQUIRED"
    return "READY_FOR_REVIEW"


# ---- Listing 21.4 — Exercise successful, missing, and unsafe joins ---------

task = Task(
    "CS3001-investigation", "WEST", 1000, 100,
    frozenset({"billing.read", "policy.read", "refund.write"}),
)
billing = Contribution(
    task.task_id, "WEST", "billing", "billing-v7", True
)
policy = Contribution(
    task.task_id, "WEST", "policy", "service-refunds-v3", True
)
branches = plan(task, now=100)
assert sum(b["cap_cents"] for b in branches.values()) == 70
assert all(b["scope"].endswith(".read") for b in branches.values())
assert join(task, [billing, policy], 100) == "READY_FOR_REVIEW"
assert join(task, [billing, policy, billing], 100) == "READY_FOR_REVIEW"
assert join(task, [billing], 100) == "INCOMPLETE"
assert join(task, [billing, replace(policy, supports=False)], 100) == "REVIEW_REQUIRED"
assert join(task, [billing, replace(billing, supports=False)], 100) == "REVIEW_CONFLICT"
assert join(task, [billing, replace(policy, tenant="EAST")], 100) == "INVALID_RESULT"
assert join(task, [billing, replace(policy, evidence="old")], 100) == "INVALID_RESULT"
assert join(task, [billing, policy], 1000) == "EXPIRED"


# ---- Listing 21.5 — Reject invalid dispatch plans --------------------------

for invalid in (
    replace(task, budget_cents=69),
    replace(task, scopes=frozenset({"billing.read"})),
    replace(task, deadline=100),
):
    try:
        plan(invalid, now=100)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid plan was accepted")
print("Coordination checks passed")
