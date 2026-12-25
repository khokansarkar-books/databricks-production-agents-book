# Listing 18.2 — Define the task snapshot and validate coverage
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 18, Section 18.6 Practical Example Calculate Task Reliability and Decide Attention

from dataclasses import dataclass, replace
from fractions import Fraction

@dataclass(frozen=True)
class Task:
    task_id: str
    deadline: int
    finished_at: int | None
    contract_ok: bool
    action_unknown: bool = False

def validate_snapshot(tasks, expected_ids, now):
    ids = [task.task_id for task in tasks]
    if len(ids) != len(set(ids)) or set(ids) != set(expected_ids):
        raise ValueError("Task snapshot coverage mismatch")
    for task in tasks:
        if type(task.deadline) is not int or task.deadline < 0:
            raise ValueError("Invalid task deadline")
        if (task.finished_at is not None
                and (type(task.finished_at) is not int
                     or not 0 <= task.finished_at <= now)):
            raise ValueError("Invalid completion timestamp")
        if (type(task.contract_ok) is not bool
                or type(task.action_unknown) is not bool):
            raise ValueError("Invalid outcome flags")
