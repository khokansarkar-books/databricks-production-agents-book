# Listing 13.3 — Calculate the named candidate plans
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 13, Section 13.6 Lab Build the Planning Baseline

def options(case, supply, now):
    gap = max(0, case["required"] - case["local"])
    transfer = min(gap, supply["transfer_cap"])
    recipes = [("keep", 0, 0), ("transfer", transfer, 0),
               ("supplier", 0, gap),
               ("split", transfer, gap - transfer)]
    results = []
    for name, t_qty, s_qty in recipes:
        arrivals = [now]
        if t_qty:
            arrivals.append(at(supply["transfer_eta"]))
        if s_qty:
            arrivals.append(at(supply["supplier_eta"]))
        cost = t_qty * supply["transfer_cents"]
        cost += s_qty * supply["supplier_cents"]
        cost += supply["supplier_fee_cents"] if s_qty else 0
        feasible = (t_qty <= supply["transfer_cap"]
                    and s_qty <= supply["supplier_cap"]
                    and max(arrivals) <= at(case["due"]))
        results.append({"name": name, "transfer": t_qty,
                        "supplier": s_qty, "cost_cents": cost,
                        "uncovered": max(0, gap-t_qty-s_qty),
                        "feasible": feasible})
    return results
