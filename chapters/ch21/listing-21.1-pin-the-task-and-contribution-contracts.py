# Listing 21.1 — Pin the task and contribution contracts
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 21, Section 21.5 Worked Example: A Bounded Specialist Join

from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Task:
    task_id: str
    tenant: str
    deadline: int
    budget_cents: int
    scopes: frozenset[str]

@dataclass(frozen=True)
class Contribution:
    task_id: str
    tenant: str
    specialist: str
    evidence: str
    supports: bool

EXPECTED = {
    "billing": ("billing-v7", "billing.read", 40),
    "policy": ("service-refunds-v3", "policy.read", 30),
}
