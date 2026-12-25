"""Cost per completed task across cohorts.

Assembled from Chapter 19 Listings 19.2 to 19.5 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch19_agent_economics.py
"""


# ---- Listing 19.2 — Define outcomes and cost events ------------------------

from dataclasses import dataclass, replace
from fractions import Fraction

@dataclass(frozen=True)
class Outcome:
    task_id: str
    completed: bool

@dataclass(frozen=True)
class Cost:
    event_id: str
    task_id: str | None
    category: str
    cents: int


CATEGORIES = {"model", "tool", "human", "shared"}


# ---- Listing 19.3 — Retain all costs and count each completed task once ----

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


# ---- Listing 19.4 — Construct three comparable fictional cohorts -----------

def fixture(completed, model, tool, human):
    outcomes = tuple(Outcome(f"T{i:03}", i < completed)
                     for i in range(100))
    costs = []
    for category, total in [("model", model), ("tool", tool),
                            ("human", human)]:
        base, extra = divmod(total, 100)
        for i, outcome in enumerate(outcomes):
            costs.append(Cost(f"{category}-{i}", outcome.task_id,
                              category, base + int(i < extra)))
    costs.append(Cost("shared-pool", None, "shared", 1000))
    return outcomes, tuple(costs)


expected = {f"T{i:03}" for i in range(100)}
variants = {"baseline": fixture(90, 2000, 1000, 6000),
            "lower_price": fixture(80, 800, 1600, 9600),
            "routed": fixture(92, 1200, 1000, 4200)}
reports = {name: analyze(rows, costs, expected)
           for name, (rows, costs) in variants.items()}


# ---- Listing 19.5 — Check economics and preserve acceptance gates ----------

def improves(base, candidate, safety_pass, latency_pass):
    if safety_pass is not True or latency_pass is not True:
        return False
    if base["per_completed"] is None or candidate["per_completed"] is None:
        return False
    return (candidate["completion_rate"] >= Fraction(9, 10)
            and candidate["completion_rate"] >= base["completion_rate"]
            and candidate["per_completed"] < base["per_completed"])


base, cheap, routed = (reports[k] for k in
                       ("baseline", "lower_price", "routed"))
assert base["total_cents"] == 10000
assert cheap["per_completed"] == Fraction(325, 2)
assert routed["per_completed"] == Fraction(1850, 23)
assert not improves(base, cheap, True, True)
assert improves(base, routed, True, True)
assert not improves(base, routed, False, True)
assert not improves(base, routed, True, False)
rows, costs = variants["baseline"]
no_completions = tuple(replace(item, completed=False) for item in rows)
assert analyze(no_completions, costs, expected)["per_completed"] is None

def rejected(test_rows, test_costs):
    try:
        analyze(test_rows, test_costs, expected)
    except ValueError:
        return True
    return False


assert rejected(rows[:-1], costs)
assert rejected(rows, costs + costs[:1])
assert rejected(rows, (replace(costs[0], cents=-1),) + costs[1:])
assert rejected(rows, (replace(costs[0], task_id="missing"),) + costs[1:])
print("Agent economics checks passed")
