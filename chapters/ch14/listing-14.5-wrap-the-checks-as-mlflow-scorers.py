# Listing 14.5 — Wrap the checks as MLflow scorers
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 14, Section 14.7 Connect the Evaluator to MLflow

import mlflow
from mlflow.entities import Feedback
from mlflow.genai.scorers import scorer


@scorer
def task_contract(outputs, expectations):
    result = assess(outputs, expectations)
    return Feedback(value=result["passed"], rationale=result["reason"])


@scorer
def evidence_available(outputs, expectations):
    return assess(outputs, expectations)["evaluable"]


@scorer
def business_completed(outputs, expectations):
    result = assess(outputs, expectations)
    return result["passed"] and outputs.get("final_state") == "COMPLETED"
