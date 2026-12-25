# Listing 10.3 — Define a file-backed checkpoint store
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 10, Section 10.8 Lab Persist and Resume a Claims Run

import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

@dataclass(frozen=True)
class Scope:
    tenant_id: str
    owner_id: str

def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("""
        CREATE TABLE IF NOT EXISTS run_state (
            tenant_id TEXT NOT NULL,
            run_id TEXT NOT NULL,
            owner_id TEXT NOT NULL,
            session_id TEXT NOT NULL,
            schema_version INTEGER NOT NULL,
            revision INTEGER NOT NULL,
            phase TEXT NOT NULL,
            intent_json TEXT NOT NULL,
            PRIMARY KEY (tenant_id, run_id)
        )
    """)
    db.commit()
    return db
