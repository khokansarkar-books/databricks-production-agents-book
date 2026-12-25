# Listing 20.5 — Reconcile without creating a new payment request
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 20, Section 20.4 Implement the Local Resolution Kernel

def reconcile(db, provider, context, proposal):
    route, intent = prepare(context, proposal)
    if route != "AUTO_ELIGIBLE":
        return route, None
    prior = db.execute("SELECT digest FROM actions WHERE key=?",
                       (intent["key"],)).fetchone()
    if not prior or prior[0] != intent["digest"]:
        return "INTENT_CONFLICT", None
    receipt = provider.lookup(intent)
    if receipt is None:
        return "UNKNOWN", None
    record(db, intent["key"], "CONFIRMED", receipt)
    return "CONFIRMED", receipt
