# Listing 20.6 — Test a lost acknowledgment and reopen both databases
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 20, Section 20.4 Implement the Local Resolution Kernel

context = ("WEST", "C-3001")
proposal = {"case_id": "CS-3001", "refund_cents": 2499}

with TemporaryDirectory() as directory:
    root = Path(directory)
    ledger_path, payment_path = root / "actions.db", root / "payments.db"
    db, provider = open_ledger(ledger_path), Payments(payment_path)
    assert submit_auto(db, provider, ("EAST", "C-3001"), proposal)[0] == "NOT_AVAILABLE"
    large = {"case_id": "CS-3002", "refund_cents": 8999}
    assert submit_auto(db, provider, context, large)[0] == "NEEDS_APPROVAL"
    assert prepare(context, {**proposal, "refund_cents": 1})[0] == "AMOUNT_MISMATCH"
    assert prepare(context, {**proposal, "refund_cents": True})[0] == "INVALID_PROPOSAL"
    assert prepare(context, {**proposal, "payment": "other"})[0] == "INVALID_PROPOSAL"
    assert submit_auto(db, provider, context, proposal, True) == ("UNKNOWN", None)
    assert submit_auto(db, provider, context, proposal) == ("UNKNOWN", None)
    db.close()
    provider.db.close()
    db, provider = open_ledger(ledger_path), Payments(payment_path)
    state, receipt = reconcile(db, provider, context, proposal)
    assert state == "CONFIRMED" and receipt.startswith("RF-")
    assert submit_auto(db, provider, context, proposal) == (state, receipt)
    assert provider.db.execute("SELECT COUNT(*) FROM refunds").fetchone()[0] == 1
    remaining = provider.db.execute(
        "SELECT remaining FROM balances WHERE payment='PAY-3001'").fetchone()[0]
    assert remaining == 0
    db.close()
    provider.db.close()

print("Customer-service resolution checks passed")
