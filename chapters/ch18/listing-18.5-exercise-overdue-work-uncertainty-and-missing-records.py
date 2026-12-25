# Listing 18.5 — Exercise overdue work, uncertainty, and missing records
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 18, Section 18.6 Practical Example Calculate Task Reliability and Decide Attention

now = 1000
tasks = (
    Task("T1", 800, 700, True),
    Task("T2", 800, 850, True),
    Task("T3", 900, None, False),
    Task("T4", 1200, None, False),
)
expected = {"T1", "T2", "T3", "T4"}
validate_snapshot(tasks, expected, now)
summary = summarize(tasks, 0, 1000, now)
assert summary == {"total": 3, "bad": 2,
                   "burn": Fraction(200, 3)}
assert attention(summary, tasks, 990, now) == "REVIEW_RELIABILITY"
assert attention(summary, tasks, 900, now) == "MONITORING_UNKNOWN"
uncertain = tasks[:-1] + (replace(tasks[-1], action_unknown=True),)
assert attention(summary, uncertain, 900, now) == "PAGE_RECONCILIATION"
empty = summarize((), 0, 1000, now)
assert attention(empty, (), 990, now) == "INSUFFICIENT_DATA"

def rejected(rows):
    try:
        validate_snapshot(rows, expected, now)
    except ValueError:
        return True
    return False


assert rejected(tasks[:-1])
assert rejected(tasks + tasks[:1])
assert rejected((replace(tasks[0], finished_at=1001),) + tasks[1:])
assert rejected((replace(tasks[0], contract_ok=1),) + tasks[1:])
print("Operational monitoring checks passed")
