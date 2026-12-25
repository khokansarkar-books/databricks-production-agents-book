# Listing 14.6 — Evaluate the frozen observations in an experiment
# Building Production Agentic Solutions on Databricks, January 2027 edition
# Chapter 14, Section 14.7 Connect the Evaluator to MLflow

mlflow.set_tracking_uri("databricks")
mlflow.set_experiment("/Shared/agent-book-evaluation")

with mlflow.start_run(run_name="task-contract-fixtures-v1"):
    mlflow.log_params({"dataset_version": "fixtures-v1",
                       "scorer_version": "task-contract-v1",
                       "evidence_mode": "fictional-observations"})
    evaluation = mlflow.genai.evaluate(
        data=records,
        scorers=[task_contract, evidence_available, business_completed])
    mlflow.log_metrics({"cohort_cost_cents": total_cost,
                        "business_completion_count": completed})
