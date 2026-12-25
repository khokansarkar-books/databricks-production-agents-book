# Listing 10.6 — Reopen the database and reject a stale update
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 10, Section 10.8 Lab Persist and Resume a Claims Run

temporary = TemporaryDirectory()
path = Path(temporary.name) / "claims-state.sqlite"
scope = Scope("TENANT-A", "specialist-west")
first = connect(path)
create_run(first, scope, "RUN-1001", "SESSION-1001", {
    "action_id": "ACT-1001", "command_fingerprint": "fixture-hash"
})
first.close()

first, second = connect(path), connect(path)
a = load_run(first, scope, "RUN-1001")
b = load_run(second, scope, "RUN-1001")
assert a["intent"]["action_id"] == "ACT-1001"
assert recovery_step(a) == "WAIT_FOR_REVIEW"
advance(first, scope, "RUN-1001", a["revision"], a["phase"], "APPROVED")
try:
    advance(second, scope, "RUN-1001", b["revision"],
            b["phase"], "APPROVED")
    raise AssertionError("A stale write was accepted")
except RuntimeError:
    pass
current = load_run(first, scope, "RUN-1001")
advance(first, scope, "RUN-1001", current["revision"],
        current["phase"], "SUBMITTING")
first.close()
first = connect(path)
assert recovery_step(load_run(first, scope, "RUN-1001")) == "RECONCILE_ACTION"
assert load_run(first, Scope("TENANT-B", scope.owner_id), "RUN-1001") is None
first.close()
second.close()
temporary.cleanup()
