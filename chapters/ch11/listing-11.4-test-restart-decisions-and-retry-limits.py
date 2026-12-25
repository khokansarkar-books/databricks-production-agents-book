# Listing 11.4 — Test restart decisions and retry limits
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 11, Section 11.6 Lab a Deterministic Recovery Planner

rng = random.Random(7)
assert decide(Checkpoint("op-1"), 0).action == "RUN"
assert retry_at(10, 3, 100, rng) is None
assert retry_at(10, 1, 20, rng, 30) is None
assert retry_at(10, 1, 100, rng, 12) >= 22

with TemporaryDirectory() as directory:
    path = Path(directory) / "checkpoint.json"
    cp = Checkpoint("op-1", "UNKNOWN", attempts=1,
                    deadline=20, cancel_requested=True)
    path.write_text(json.dumps(asdict(cp)), encoding="utf-8")
    saved = json.loads(path.read_text(encoding="utf-8"))
    resumed = Checkpoint(**saved)
    assert decide(resumed, 30).action == "RECONCILE"

assert decide(Checkpoint("op-2", attempts=3), 0).action == "REVIEW"
assert decide(Checkpoint("op-3", next_at=50), 10).action == "WAIT"
assert decide(Checkpoint("op-4", cancel_requested=True), 0).action == "CANCEL_LOCAL"
assert decide(Checkpoint("op-5", "WAITING_EXTERNAL"), 0).action == "OBSERVE"
assert decide(Checkpoint("op-6", "COMPLETED"), 0).action == "STOP"
print("Recovery planner checks passed")
