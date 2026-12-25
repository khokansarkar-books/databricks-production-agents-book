# Listing 12.5 — Exercise unsafe requests and a valid decision
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 12, Section 12.6 Lab Record a Bounded Approval Decision

reviewer = Actor("reviewer-1", "WEST",
                 frozenset({"claims_reviewer"}))
shown = digest(intent)

def attempt(actor=reviewer, revision=0, shown_hash=shown,
            now=10, policy="claims-v1", decision="APPROVED"):
    return record(db, actor, revision, shown_hash,
                  decision, now, policy, "Evidence reviewed")

def must_reject(call):
    try:
        call()
    except (ValueError, PermissionError):
        return
    raise AssertionError("unsafe decision accepted")


must_reject(lambda: attempt(Actor("requester-1", "WEST",
                           frozenset({"claims_reviewer"}))))
must_reject(lambda: attempt(Actor("other", "EAST",
                           frozenset({"claims_reviewer"}))))
must_reject(lambda: attempt(Actor("reader", "WEST", frozenset())))
must_reject(lambda: attempt(revision=1))
must_reject(lambda: attempt(shown_hash="different"))
must_reject(lambda: attempt(now=100))
must_reject(lambda: attempt(policy="claims-v2"))
must_reject(lambda: attempt(decision="SEND_NOW"))
assert db.execute("SELECT count(*) FROM audit").fetchone()[0] == 0
accepted = attempt()
must_reject(lambda: attempt())
assert db.execute("SELECT count(*) FROM audit").fetchone()[0] == 1
row = db.execute("SELECT * FROM reviews").fetchone()
assert row["status"] == "APPROVED" and row["revision"] == 1
assert row["decision_id"] == accepted
print("Approval ledger checks passed")
