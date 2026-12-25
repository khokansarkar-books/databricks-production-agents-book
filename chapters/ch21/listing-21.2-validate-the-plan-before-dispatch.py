# Listing 21.2 — Validate the plan before dispatch
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 21, Section 21.5 Worked Example: A Bounded Specialist Join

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
