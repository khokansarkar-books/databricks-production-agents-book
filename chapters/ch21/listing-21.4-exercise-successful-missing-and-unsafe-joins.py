# Listing 21.4 — Exercise successful, missing, and unsafe joins
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 21, Section 21.5 Worked Example: A Bounded Specialist Join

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
