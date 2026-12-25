# Listing 19.3 — Retain all costs and count each completed task once
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 19, Section 19.7 Practical Example Compare Three Designs

def analyze(outcomes, costs, expected_ids):
    ids = [item.task_id for item in outcomes]
    if len(ids) != len(set(ids)) or set(ids) != set(expected_ids):
        raise ValueError("Task population mismatch")
    if any(type(item.completed) is not bool for item in outcomes):
        raise ValueError("Invalid completion flag")
    events = [item.event_id for item in costs]
    if len(events) != len(set(events)):
        raise ValueError("Duplicate cost event")
    by_category = dict.fromkeys(CATEGORIES, 0)
    for item in costs:
        if (item.category not in CATEGORIES
                or type(item.cents) is not int or item.cents < 0):
            raise ValueError("Invalid allocated cost")
        if item.category == "shared":
            if item.task_id is not None:
                raise ValueError("Shared cost must enter once at cohort level")
        elif item.task_id not in set(ids):
            raise ValueError("Cost has no admitted task")
        by_category[item.category] += item.cents
    completed = sum(item.completed for item in outcomes)
    total = sum(by_category.values())
    return {"admitted": len(ids), "completed": completed,
            "total_cents": total, "categories": by_category,
            "per_completed": Fraction(total, completed) if completed else None,
            "completion_rate": Fraction(completed, len(ids)) if ids else None}
