# Listing 4.1 — claims_data.py
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 4, Section 4.5 Build a Synthetic Evidence Tool

import re

REQUIRED = ("claim_form", "repair_estimate")
CLAIMS = {
    "CLM-1001": ("claim_form",),
    "CLM-1002": ("claim_form", "repair_estimate"),
}


def inspect_claim(claim_id: str) -> dict:
    """Inspect synthetic claim documents; never approve a claim."""
    if not isinstance(claim_id, str):
        return {"status": "invalid_identifier"}
    key = claim_id.strip().upper()
    if not re.fullmatch(r"CLM-[0-9]{4}", key):
        return {"status": "invalid_identifier"}
    if key not in CLAIMS:
        return {"status": "not_available", "claim_id": key}

    received = list(CLAIMS[key])
    missing = sorted(set(REQUIRED) - set(received))
    return {
        "claim_id": key,
        "status": "needs_information" if missing
                  else "ready_for_review",
        "received_documents": received,
        "missing_documents": missing,
        "evidence_ref": f"synthetic-fixture:{key}:v1",
    }
