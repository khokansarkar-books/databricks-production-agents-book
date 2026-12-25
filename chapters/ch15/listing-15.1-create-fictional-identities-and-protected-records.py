# Listing 15.1 — Create fictional identities and protected records
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 15, Section 15.6 Lab Build a Restricted Retrieval Gateway

from dataclasses import dataclass
import json
import re
import sqlite3

@dataclass(frozen=True)
class Context:
    subject: str
    tenant: str
    scopes: frozenset

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript("""
CREATE TABLE claims (
 tenant TEXT, claim_id TEXT, status TEXT, missing_documents INTEGER,
 private_note TEXT, PRIMARY KEY (tenant, claim_id)
);
CREATE TABLE grants (
 subject TEXT, tenant TEXT, claim_id TEXT,
 PRIMARY KEY (subject, tenant, claim_id)
);
""")

with db:
    db.executemany("INSERT INTO claims VALUES (?,?,?,?,?)", [
        ("WEST", "CLM-1001", "DOCUMENTS_PENDING", 2, "TEST_SECRET_WEST"),
        ("WEST", "CLM-1002", "IN_REVIEW", 0, "UNASSIGNED_NOTE"),
        ("EAST", "CLM-2001", "IN_REVIEW", 0, "TEST_SECRET_EAST")])
    db.execute("INSERT INTO grants VALUES (?,?,?)",
               ("specialist-1", "WEST", "CLM-1001"))
