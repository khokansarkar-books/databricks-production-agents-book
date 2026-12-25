# Listing 10.5 — Advance with a conditional update
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 10, Section 10.8 Lab Persist and Resume a Claims Run

TRANSITIONS = {
    "AWAITING_REVIEW": {"APPROVED", "REJECTED"},
    "APPROVED": {"SUBMITTING"},
    "SUBMITTING": {"UNKNOWN", "ACCEPTED", "REJECTED"},
    "UNKNOWN": {"ACCEPTED", "REJECTED"},
}

def advance(db, scope, run_id, revision, phase, next_phase):
    if next_phase not in TRANSITIONS.get(phase, set()):
        raise ValueError("Invalid transition")
    with db:
        changed = db.execute("""
            UPDATE run_state
            SET phase = ?, revision = revision + 1
            WHERE tenant_id = ? AND owner_id = ? AND run_id = ?
              AND schema_version = 1 AND revision = ? AND phase = ?
        """, (
            next_phase, scope.tenant_id, scope.owner_id,
            run_id, revision, phase,
        )).rowcount
        if changed != 1:
            raise RuntimeError("Checkpoint conflict or unavailable run")

def recovery_step(record):
    return {
        "AWAITING_REVIEW": "WAIT_FOR_REVIEW",
        "APPROVED": "REVALIDATE_BEFORE_EXECUTION",
        "SUBMITTING": "RECONCILE_ACTION",
        "UNKNOWN": "RECONCILE_ACTION",
        "ACCEPTED": "LOAD_VERIFIED_RECEIPT",
        "REJECTED": "RETURN_REJECTION",
    }[record["phase"]]
