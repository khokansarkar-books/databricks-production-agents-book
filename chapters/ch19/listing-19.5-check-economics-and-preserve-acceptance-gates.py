# Listing 19.5 — Check economics and preserve acceptance gates
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 19, Section 19.7 Practical Example Compare Three Designs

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
