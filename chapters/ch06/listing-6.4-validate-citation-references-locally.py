# Listing 6.4 — Validate citation references locally
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 6, Section 6.7 Assemble Answers with Verifiable Citations

def validate_citations(answer, evidence):
    errors = []
    for claim in answer.get("claims", []):
        refs = claim.get("citations", [])
        if not refs:
            errors.append("Missing citation")
        for ref in refs:
            item = evidence.get(ref.get("evidence_id"))
            if item is None:
                errors.append("Unknown evidence")
                continue
            quote = ref.get("quote", "")
            if not isinstance(quote, str) or not quote.strip():
                errors.append("Missing quotation")
            elif quote not in item["excerpt"]:
                errors.append("Quotation mismatch")
    return errors
