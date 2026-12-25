# Listing 4.2 — check_claims.py
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 4, Section 4.6 Check the Tool without a Model

from claims_data import inspect_claim


def main():
    first = inspect_claim("CLM-1001")
    assert first["status"] == "needs_information"
    assert first["missing_documents"] == ["repair_estimate"]

    second = inspect_claim("CLM-1002")
    assert second["status"] == "ready_for_review"
    assert second["missing_documents"] == []

    assert inspect_claim("CLM-9999")["status"] == "not_available"
    assert inspect_claim("wrong")["status"] == "invalid_identifier"
    assert inspect_claim(" clm-1001 ") == first

    first["received_documents"].append("unexpected")
    assert "unexpected" not in inspect_claim(
        "CLM-1001"
    )["received_documents"]
    print("Synthetic evidence checks passed.")


if __name__ == "__main__":
    main()
