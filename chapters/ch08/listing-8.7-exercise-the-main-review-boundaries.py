# Listing 8.7 — Exercise the main review boundaries
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 8, Section 8.10 Test Success and Failure Paths

def evaluate_fixture(data, session=west, claim_id="CLM-1001"):
    return prepare_review(session, claim_id, FixturePorts(data), NOW)

ready = deepcopy(FIXTURE)
ready["inventory"]["accepted_types"] += ("repair_estimate",)
assert evaluate_fixture(ready)["outcome"] == "READY_FOR_REVIEW"

incomplete = deepcopy(FIXTURE)
incomplete["inventory"]["complete"] = False
assert evaluate_fixture(incomplete)["reason"] == "INVENTORY_NOT_VERIFIED"

exception = deepcopy(FIXTURE)
exception["claim"]["exception_state"] = "UNRESOLVED"
assert evaluate_fixture(exception)["outcome"] == "HUMAN_REVIEW"

wrong_version = deepcopy(FIXTURE)
wrong_version["policy"]["version"] = "2"
assert evaluate_fixture(wrong_version)["reason"] == "POLICY_NOT_VERIFIED"

east = Session("specialist-east", ("EAST",))
denied = evaluate_fixture(FIXTURE, east)
unknown = evaluate_fixture(FIXTURE, west, "CLM-9999")
assert denied == unknown
assert denied["citation"] is None and denied["draft"] is None
