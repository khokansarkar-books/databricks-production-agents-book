# Listing 16.2 — Bind evaluation evidence to the manifest
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 16, Section 16.6 Practical Example: Bind Review to a Release

report = {
    "manifest_digest": digest(manifest),
    "dataset": "claims-release-cases/6",
    "scorer": "claims-contract-scorer/4",
    "expected": 100,
    "evaluated": 100,
    "passed": 99,
    "critical_violations": 0,
}

def review_subject(candidate, evidence):
    return digest({"manifest_digest": digest(candidate),
                   "report_digest": digest(evidence)})
