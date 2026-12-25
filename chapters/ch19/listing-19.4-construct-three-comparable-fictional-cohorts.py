# Listing 19.4 — Construct three comparable fictional cohorts
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 19, Section 19.7 Practical Example Compare Three Designs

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
