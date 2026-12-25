# Listing 13.4 — Select a proposal within the policy ceiling
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 13, Section 13.6 Lab Build the Planning Baseline

def recommend(case, supply, now, budget_cents=50000):
    check(case, supply, now)
    if case["local"] >= case["required"]:
        return {"status": "NO_SHORTFALL"}
    candidates = options(case, supply, now)
    eligible = [p for p in candidates if p["feasible"]
                and p["uncovered"] == 0
                and p["cost_cents"] <= budget_cents]
    if not eligible:
        return {"status": "HANDOFF", "candidates": candidates}
    best = min(eligible, key=lambda p: (p["cost_cents"], p["name"]))
    return {"status": "WAITING_REVIEW", "plan": best,
            "candidates": candidates}
