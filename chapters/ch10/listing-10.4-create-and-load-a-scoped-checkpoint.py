# Listing 10.4 — Create and load a scoped checkpoint
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 10, Section 10.8 Lab Persist and Resume a Claims Run

def create_run(db, scope, run_id, session_id, intent):
    with db:
        db.execute("""
            INSERT INTO run_state VALUES (?, ?, ?, ?, 1, 0, ?, ?)
        """, (
            scope.tenant_id, run_id, scope.owner_id, session_id,
            "AWAITING_REVIEW", json.dumps(intent, sort_keys=True),
        ))

def load_run(db, scope, run_id):
    row = db.execute("""
        SELECT * FROM run_state
        WHERE tenant_id = ? AND owner_id = ? AND run_id = ?
    """, (scope.tenant_id, scope.owner_id, run_id)).fetchone()
    if row is None:
        return None
    if row["schema_version"] != 1:
        raise ValueError("Unsupported checkpoint schema")
    result = dict(row)
    result["intent"] = json.loads(result.pop("intent_json"))
    return result
