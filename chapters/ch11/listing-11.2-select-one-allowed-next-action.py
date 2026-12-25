# Listing 11.2 — Select one allowed next action
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 11, Section 11.6 Lab a Deterministic Recovery Planner

TERMINAL = {"COMPLETED", "CANCELLED", "REJECTED"}

def decide(cp, now):
    if cp.status in TERMINAL:
        return Decision("STOP", "terminal")
    if cp.status in {"SUBMITTING", "UNKNOWN"}:
        return Decision("RECONCILE", "outcome uncertain")
    if cp.status == "WAITING_EXTERNAL":
        return Decision("OBSERVE", "provider owns work")
    if cp.status == "WAITING_REVIEW":
        return Decision("REVIEW", "human decision needed")
    if cp.status not in {"READY", "WAITING_RETRY"}:
        return Decision("REVIEW", "unrecognized state")
    if cp.cancel_requested:
        return Decision("CANCEL_LOCAL", "no action in flight")
    if now >= cp.deadline:
        return Decision("REVIEW", "automatic deadline reached")
    if cp.attempts >= 3:
        return Decision("REVIEW", "attempt budget exhausted")
    if now < cp.next_at:
        return Decision("WAIT", "not due")
    return Decision("RUN", "eligible")
