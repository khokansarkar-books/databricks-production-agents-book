# Local labs

Each file joins one chapter's local listings in book order, so the chapter runs as a single program. The code is the printed listing code; see [`../ERRATA.md`](../ERRATA.md) for the small additions. All data is fictional, and every lab uses only the Python standard library (3.10 or later).

```bash
python run_all.py          # run every lab
python ch08_claims_assistant.py   # run one
```

| File | Chapter and listings | What it checks |
| --- | --- | --- |
| `ch04_first_agent/check_claims.py` | 4.1–4.2 | The synthetic claims data used by the first agent |
| `ch06_citation_check.py` | 6.4 | Citation references point at retrieved evidence |
| `ch08_claims_assistant.py` | 8.1–8.7 | **Project One:** evidence-backed claims review, access boundaries and human review |
| `ch09_controlled_actions.py` | 9.2–9.6 | Approved, single dispatch and recovery from a lost reply |
| `ch10_durable_checkpoints.py` | 10.3–10.6 | Scoped checkpoints, conditional updates and stale-update rejection |
| `ch11_recovery_planner.py` | 11.1–11.4 | Restart decisions and bounded retry timing |
| `ch12_approval_ledger.py` | 12.1–12.5 | Approvals bound to the stored intent, with audit events |
| `ch13_supply_chain_exception_agent.py` | 13.1–13.6 | **Project Two:** candidate plans, policy ceiling and intent binding |
| `ch14_task_success_evaluator.py` | 14.1–14.4 | Complete-task success and total cohort cost |
| `ch15_retrieval_gateway.py` | 15.1–15.5 | Authorized tools, argument checks and data projection |
| `ch16_release_governance.py` | 16.1–16.5 | Release manifest, evaluation evidence and reviewer authority |
| `ch17_deployment_verification.py` | 17.3–17.5 | Fresh and complete deployment evidence |
| `ch18_operational_monitoring.py` | 18.2–18.5 | Overdue work, uncertainty and missing monitoring |
| `ch19_agent_economics.py` | 19.2–19.5 | Cost per completed task across comparable cohorts |
| `ch20_customer_service_resolution.py` | 20.1–20.6 | **Project Three:** intent before dispatch, lost acknowledgment and reconciliation |
| `ch21_coordination.py` | 21.1–21.5 | Multi-agent plan validation and conservative joins |

Listings that need a Databricks workspace (for example Agent Bricks, Unity Catalog SQL, Genie, managed memory, MLflow evaluation and bundles) are in [`../chapters`](../chapters) only.
