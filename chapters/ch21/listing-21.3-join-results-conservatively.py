# Listing 21.3 — Join results conservatively
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 21, Section 21.5 Worked Example: A Bounded Specialist Join

def join(task, results, now):
    if now >= task.deadline:
        return "EXPIRED"
    seen = {}
    for result in results:
        if not isinstance(result, Contribution):
            return "INVALID_RESULT"
        if (result.task_id, result.tenant) != (
            task.task_id, task.tenant
        ):
            return "INVALID_RESULT"
        expected = EXPECTED.get(result.specialist)
        if expected is None or result.evidence != expected[0]:
            return "INVALID_RESULT"
        if type(result.supports) is not bool:
            return "INVALID_RESULT"
        prior = seen.get(result.specialist)
        if prior is not None and prior != result:
            return "REVIEW_CONFLICT"
        seen[result.specialist] = result
    if set(seen) != set(EXPECTED):
        return "INCOMPLETE"
    if not all(result.supports for result in seen.values()):
        return "REVIEW_REQUIRED"
    return "READY_FOR_REVIEW"
