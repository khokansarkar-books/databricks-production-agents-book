# Listing 17.3 — Define normalized deployment evidence
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 17, Section 17.7 Practical Example Verify the Intended Release

from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Probe:
    name: str
    deployment: str
    checked_at: int
    passed: bool

@dataclass(frozen=True)
class Observation:
    deployment: str
    target: str
    release: str
    state: str
    checked_at: int
    probes: tuple[Probe, ...]

REQUIRED = frozenset({"ready", "claims_task", "denial"})
