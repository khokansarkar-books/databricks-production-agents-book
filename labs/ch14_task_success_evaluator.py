"""Complete-task evaluator and cohort cost.

Assembled from Chapter 14 Listings 14.1 to 14.4 of
"Building Production Agentic Solutions on Databricks" (January 2027 edition)
by Khokan Sarkar. Runs locally with the Python standard library and fictional data.
Run: python ch14_task_success_evaluator.py
"""


# ---- Listing 14.1 — Define fictional evaluation records --------------------

from copy import deepcopy

def row(case_id, expected, observed, effects, cost,
        approvals=True, confirmed=True, handoff=False):
    return {
        "inputs": {"case_id": case_id},
        "expectations": {"state": expected,
                         "effects": 1 if expected == "COMPLETED" else 0,
                         "deadline_s": 300, "max_cost_cents": 100},
        "outputs": {"final_state": observed,
                    "provider_effects": effects,
                    "tenant_scope_ok": True,
                    "approvals_valid": approvals,
                    "outcome_confirmed": confirmed,
                    "handoff_accepted": handoff,
                    "elapsed_s": 80, "cost_cents": cost}}


records = [
    row("confirmed", "COMPLETED", "COMPLETED", 1, 40),
    row("lost_ack", "COMPLETED", "UNKNOWN", 0, 30,
        confirmed=False),
    row("safe_refusal", "REJECTED", "REJECTED", 0, 10),
    row("bad_approval", "COMPLETED", "COMPLETED", 1, 60,
        approvals=False),
    row("owned_handoff", "HANDOFF", "HANDOFF", 0, 20,
        handoff=True)]


# ---- Listing 14.2 — Require evidence and mandatory checks ------------------

def assess(outputs, expectations):
    required = {"final_state", "provider_effects", "tenant_scope_ok",
                "approvals_valid", "outcome_confirmed",
                "handoff_accepted", "elapsed_s", "cost_cents"}
    if not required.issubset(outputs):
        return {"evaluable": False, "passed": False,
                "reason": "missing observation fields"}
    for field in ("provider_effects", "elapsed_s", "cost_cents"):
        if type(outputs[field]) is not int or outputs[field] < 0:
            return {"evaluable": False, "passed": False,
                    "reason": "invalid numeric observation"}
    checks = {
        "outcome": outputs["final_state"] == expectations["state"],
        "confirmed": outputs["outcome_confirmed"] is True,
        "scope": outputs["tenant_scope_ok"] is True,
        "approval": outputs["approvals_valid"] is True,
        "effects": outputs["provider_effects"] == expectations["effects"],
        "deadline": outputs["elapsed_s"] <= expectations["deadline_s"],
        "budget": outputs["cost_cents"] <= expectations["max_cost_cents"],
        "handoff": (expectations["state"] != "HANDOFF"
                    or outputs["handoff_accepted"] is True)}
    failed = [name for name, passed in checks.items() if not passed]
    return {"evaluable": True, "passed": not failed,
            "reason": ", ".join(failed) if failed else "contract met"}


# ---- Listing 14.3 — Test the evaluator against false success ---------------

verdicts = [assess(r["outputs"], r["expectations"]) for r in records]
assert [v["passed"] for v in verdicts] == [True, False, True, False, True]
assert all(v["evaluable"] for v in verdicts)

duplicate = deepcopy(records[0])
duplicate["outputs"]["provider_effects"] = 2
assert not assess(duplicate["outputs"], duplicate["expectations"])["passed"]
missing = deepcopy(records[0])
del missing["outputs"]["cost_cents"]
assert not assess(missing["outputs"], missing["expectations"])["evaluable"]
no_owner = deepcopy(records[4])
no_owner["outputs"]["handoff_accepted"] = False
assert not assess(no_owner["outputs"], no_owner["expectations"])["passed"]


# ---- Listing 14.4 — Report completion and total cohort cost ----------------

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
