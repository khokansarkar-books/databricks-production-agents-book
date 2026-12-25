# Listing 21.5 — Reject invalid dispatch plans
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 21, Section 21.5 Worked Example: A Bounded Specialist Join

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
