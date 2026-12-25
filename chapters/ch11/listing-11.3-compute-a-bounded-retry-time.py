# Listing 11.3 — Compute a bounded retry time
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 11, Section 11.6 Lab a Deterministic Recovery Planner

def retry_at(now, failed_attempt, deadline, rng,
             retry_after=None):
    if failed_attempt not in (1, 2):
        return None
    ceiling = min(8, 2 ** (failed_attempt - 1))
    delay = rng.uniform(0, ceiling)
    if retry_after is not None:
        if retry_after < 0:
            raise ValueError("negative server delay")
        delay = max(delay, retry_after)
    due = now + max(1, int(delay + 0.999999))
    return due if due < deadline else None
