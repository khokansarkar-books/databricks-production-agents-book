# Listing 13.6 — Test arithmetic and decision boundaries
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 13, Section 13.6 Lab Build the Planning Baseline

def must_reject(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("invalid evidence accepted")


result = recommend(case, supply, NOW)
assert result["status"] == "WAITING_REVIEW"
plan = result["plan"]
assert (plan["transfer"], plan["supplier"]) == (50, 40)
assert plan["cost_cents"] == 45000 and plan["uncovered"] == 0
assert case["local"] + plan["transfer"] + plan["supplier"] == 120
assert recommend(case, supply, NOW, 40000)["status"] == "HANDOFF"
limited = dict(supply, supplier_cap=30)
assert recommend(case, limited, NOW)["status"] == "HANDOFF"
late = dict(supply, supplier_eta="2026-11-03T16:00:00+00:00")
assert recommend(case, late, NOW)["status"] == "HANDOFF"
must_reject(lambda: recommend(case, dict(supply, tenant="EAST"), NOW))
must_reject(lambda: recommend(case, dict(supply, uom="CASE"), NOW))
must_reject(lambda: recommend(case, supply, NOW + timedelta(hours=1)))
stale = dict(supply, observed="2026-10-30T06:00:00+00:00")
must_reject(lambda: recommend(case, stale, NOW))
intent, bound_hash = make_intent(case, supply, result)
assert len(bound_hash) == 64 and intent["max_incremental_cents"] == 45000
assert make_intent(case, supply, result)[1] == bound_hash
changed = dict(case, destination="DC-C")
assert make_intent(changed, supply, result)[1] != bound_hash
print("Supply-chain planning checks passed")
