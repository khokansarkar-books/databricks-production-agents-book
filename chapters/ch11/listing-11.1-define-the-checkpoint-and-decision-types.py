# Listing 11.1 — Define the checkpoint and decision types
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 11, Section 11.6 Lab a Deterministic Recovery Planner

from dataclasses import asdict, dataclass
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import random

@dataclass(frozen=True)
class Checkpoint:
    operation_id: str
    status: str = "READY"
    attempts: int = 0
    next_at: int = 0
    deadline: int = 100
    cancel_requested: bool = False

@dataclass(frozen=True)
class Decision:
    action: str
    reason: str
