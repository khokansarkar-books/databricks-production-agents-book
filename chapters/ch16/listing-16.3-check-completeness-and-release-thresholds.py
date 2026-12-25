# Listing 16.3 — Check completeness and release thresholds
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 16, Section 16.6 Practical Example: Bind Review to a Release

def evidence_errors(candidate, evidence):
    errors = []
    if evidence.get("manifest_digest") != digest(candidate):
        errors.append("Evaluation belongs to another manifest")
    if (evidence.get("dataset") != "claims-release-cases/6"
            or evidence.get("scorer") != "claims-contract-scorer/4"):
        errors.append("Unexpected evaluation inputs")
    fields = ("expected", "evaluated", "passed",
              "critical_violations")
    if any(type(evidence.get(k)) is not int
           or evidence[k] < 0 for k in fields):
        return errors + ["Invalid evaluation counts"]
    total = evidence["expected"]
    if total != 100 or evidence["evaluated"] != total:
        errors.append("Incomplete evaluation coverage")
    if evidence["passed"] > evidence["evaluated"]:
        errors.append("Impossible pass count")
    if evidence["critical_violations"] > evidence["evaluated"]:
        errors.append("Impossible violation count")
    if evidence["passed"] * 100 < 98 * total:
        errors.append("Task success below release threshold")
    if evidence["critical_violations"] != 0:
        errors.append("Critical violation blocks release")
    return errors
