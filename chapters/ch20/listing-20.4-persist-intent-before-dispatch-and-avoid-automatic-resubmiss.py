# Listing 20.4 — Persist intent before dispatch and avoid automatic resubmission
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 20, Section 20.4 Implement the Local Resolution Kernel

def open_ledger(path):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS actions "
               "(key TEXT PRIMARY KEY, digest TEXT, status TEXT, receipt TEXT)")
    db.commit()
    return db

def record(db, key, status, receipt=None):
    with db:
        db.execute("UPDATE actions SET status=?,receipt=? WHERE key=?",
                   (status, receipt, key))

def submit_auto(db, provider, context, proposal, lose_ack=False):
    route, intent = prepare(context, proposal)
    if route != "AUTO_ELIGIBLE":
        return route, None
    with db:
        db.execute("BEGIN IMMEDIATE")
        prior = db.execute("SELECT digest,status,receipt FROM actions WHERE key=?",
                           (intent["key"],)).fetchone()
        if prior:
            if prior[0] != intent["digest"]:
                return "INTENT_CONFLICT", None
            return prior[1], prior[2]
        db.execute("INSERT INTO actions VALUES (?,?,?,NULL)",
                   (intent["key"], intent["digest"], "SUBMITTING"))
    try:
        receipt = provider.refund(intent, lose_ack=lose_ack)
    except Exception:
        record(db, intent["key"], "UNKNOWN")
        return "UNKNOWN", None
    record(db, intent["key"], "CONFIRMED", receipt)
    return "CONFIRMED", receipt
