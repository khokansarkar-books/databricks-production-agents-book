# Listing 19.2 — Define outcomes and cost events
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 19, Section 19.7 Practical Example Compare Three Designs

from dataclasses import dataclass, replace
from fractions import Fraction

@dataclass(frozen=True)
class Outcome:
    task_id: str
    completed: bool

@dataclass(frozen=True)
class Cost:
    event_id: str
    task_id: str | None
    category: str
    cents: int


CATEGORIES = {"model", "tool", "human", "shared"}
