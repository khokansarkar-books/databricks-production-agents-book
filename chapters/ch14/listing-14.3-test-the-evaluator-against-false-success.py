# Listing 14.3 — Test the evaluator against false success
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 14, Section 14.6 Lab Score Complete Task Contracts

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
