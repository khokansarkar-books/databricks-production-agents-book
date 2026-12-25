# Listing 13.1 — Define the scenario and time parser
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 13, Section 13.6 Lab Build the Planning Baseline

from datetime import datetime, timedelta
from hashlib import sha256
import json

def at(value):
    result = datetime.fromisoformat(value)
    if result.tzinfo is None:
        raise ValueError("timezone required")
    return result


NOW = at("2026-10-30T12:00:00+00:00")
case = {"tenant": "WEST", "exception": "EX-2001",
        "order": "SO-2001", "sku": "SKU-A100", "uom": "EA",
        "currency": "USD", "required": 120, "local": 30,
        "destination": "DC-A", "version": "case-v4",
        "due": "2026-11-02T18:00:00+00:00"}
