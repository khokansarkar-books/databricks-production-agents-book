# Listing 15.2 — Authorize and project a claim summary
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 15, Section 15.6 Lab Build a Restricted Retrieval Gateway

def read_summary(db, context, claim_id):
    if "claims:read" not in context.scopes:
        raise PermissionError("claim unavailable")
    if not isinstance(claim_id, str):
        raise PermissionError("claim unavailable")
    if re.fullmatch(r"CLM-[0-9]{4}", claim_id) is None:
        raise PermissionError("claim unavailable")
    row = db.execute(
        "SELECT c.claim_id, c.status, c.missing_documents "
        "FROM claims c JOIN grants g "
        "ON c.tenant=g.tenant AND c.claim_id=g.claim_id "
        "WHERE g.subject=? AND g.tenant=? AND c.claim_id=?",
        (context.subject, context.tenant, claim_id)).fetchone()
    if row is None:
        raise PermissionError("claim unavailable")
    return dict(row)
