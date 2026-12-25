# Listing 14.4 — Report completion and total cohort cost
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 14, Section 14.6 Lab Score Complete Task Contracts

passed = sum(v["passed"] for v in verdicts)
evaluable = sum(v["evaluable"] for v in verdicts)
completed = sum(v["passed"] and r["outputs"]["final_state"] == "COMPLETED"
                for r, v in zip(records, verdicts))
completion_cases = sum(r["expectations"]["state"] == "COMPLETED"
                       for r in records)
total_cost = sum(r["outputs"]["cost_cents"] for r in records)
cost_per_completion = total_cost / completed if completed else None
summary = {"contract_passes": passed, "cohort_size": len(records),
           "evaluable": evaluable, "business_completions": completed,
           "completion_eligible_cases": completion_cases,
           "total_cost_cents": total_cost,
           "cost_per_completion_cents": cost_per_completion}
assert (passed, evaluable, completed, completion_cases) == (3, 5, 1, 3)
assert total_cost == 160 and cost_per_completion == 160
print(summary)
