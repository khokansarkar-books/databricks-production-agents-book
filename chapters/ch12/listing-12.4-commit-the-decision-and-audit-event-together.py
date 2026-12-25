# Listing 12.4 — Commit the decision and audit event together
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 12, Section 12.6 Lab Record a Bounded Approval Decision

def record(db, actor, expected_revision, shown_hash,
           decision, now, current_policy, reason):
    if not reason.strip():
        raise ValueError("decision reason required")
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT * FROM reviews WHERE id=?",
                         ("review-1",)).fetchone()
        validate(row, actor, expected_revision, shown_hash,
                 decision, now, current_policy)
        decision_id = str(uuid4())
        result = db.execute(
            "UPDATE reviews SET status=?, reviewer=?, "
            "decision_id=?, revision=revision+1 "
            "WHERE id=? AND revision=? AND status='PENDING'",
            (decision, actor.subject, decision_id,
             row["id"], expected_revision))
        if result.rowcount != 1:
            raise ValueError("concurrent decision")
        db.execute("INSERT INTO audit VALUES (?,?,?,?,?,?)",
                   (decision_id, row["id"], actor.subject,
                    decision, now, reason))
    return decision_id
