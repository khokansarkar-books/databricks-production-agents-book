# Listing 20.2 — Validate a candidate and reconstruct its authority
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 20, Section 20.4 Implement the Local Resolution Kernel

def prepare(context, proposal):
    if not isinstance(proposal, dict) or set(proposal) != {
            "case_id", "refund_cents"}:
        return "INVALID_PROPOSAL", None
    case_id, amount = proposal["case_id"], proposal["refund_cents"]
    if (not isinstance(case_id, str) or type(amount) is not int
            or amount <= 0):
        return "INVALID_PROPOSAL", None
    case = CASES.get(case_id)
    if case is None or context != (case.tenant, case.customer):
        return "NOT_AVAILABLE", None
    if not case.duplicate:
        return "HANDOFF_EVIDENCE", None
    if amount != case.cents:
        return "AMOUNT_MISMATCH", None
    body = {"case_id": case_id, "tenant": case.tenant,
            "customer": case.customer, "payment": case.payment,
            "cents": amount, "currency": "USD", "policy": POLICY,
            "evidence": case.evidence}
    key = fingerprint([case.tenant, case.payment, "duplicate_capture"])
    intent = {"key": key, "digest": fingerprint(body), "body": body}
    return ("AUTO_ELIGIBLE" if amount <= 2500
            else "NEEDS_APPROVAL"), intent
