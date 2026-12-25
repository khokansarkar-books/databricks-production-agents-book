# Listing 14.2 — Require evidence and mandatory checks
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 14, Section 14.6 Lab Score Complete Task Contracts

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
