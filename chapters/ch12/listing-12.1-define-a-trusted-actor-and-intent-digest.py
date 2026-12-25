# Listing 12.1 — Define a trusted actor and intent digest
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 12, Section 12.6 Lab Record a Bounded Approval Decision

from dataclasses import dataclass
from hashlib import sha256
import json
import sqlite3
from uuid import uuid4

@dataclass(frozen=True)
class Actor:
    subject: str
    tenant: str
    roles: frozenset

def encode(intent):
    return json.dumps(intent, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)

def digest(intent):
    return sha256(encode(intent).encode("utf-8")).hexdigest()
