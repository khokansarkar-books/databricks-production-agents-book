# Listing 18.3 — Count overdue and late tasks in the denominator
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 18, Section 18.6 Practical Example Calculate Task Reliability and Decide Attention

def summarize(tasks, start, end, now):
    if not 0 <= start < end <= now:
        raise ValueError("Reporting window has not closed")
    cohort = [task for task in tasks
              if start <= task.deadline < end]
    good = sum(
        task.finished_at is not None
        and task.finished_at <= task.deadline
        and task.contract_ok
        and not task.action_unknown
        for task in cohort
    )
    total = len(cohort)
    bad = total - good
    burn = Fraction(bad, total) / Fraction(1, 100) if total else None
    return {"total": total, "bad": bad, "burn": burn}
