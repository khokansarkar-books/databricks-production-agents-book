# Listing 20.1 — Define trusted case evidence and policy
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 20, Section 20.4 Implement the Local Resolution Kernel

from dataclasses import dataclass, replace
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sqlite3

@dataclass(frozen=True)
class Case:
    tenant: str
    customer: str
    payment: str
    cents: int
    duplicate: bool
    evidence: str

POLICY = "service-refunds-v3"
CASES = {
    "CS-3001": Case("WEST", "C-3001", "PAY-3001",
                    2499, True, "billing-v7"),
    "CS-3002": Case("WEST", "C-3001", "PAY-3002",
                    8999, True, "billing-v4"),
    "CS-3003": Case("WEST", "C-3001", "PAY-3003",
                    1999, False, "billing-v2"),
}

def fingerprint(value):
    text = json.dumps(value, sort_keys=True, separators=(",", ":"))
    return sha256(text.encode()).hexdigest()
