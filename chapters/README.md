# Chapter listings

Every code listing from *Building Production Agentic Solutions on Databricks* (January 2027 edition), one file each, exactly as printed. Files are named by listing number; short commands without a listing number are named by section (`4.2-snippet-1.sh`).

To run the local labs, use the assembled files in [`../labs`](../labs) instead: they join each chapter's listings in order.

## Chapter 4: Building the Foundation: Development Environments and Your First Agent

| File | Listing | Section |
| --- | --- | --- |
| [`4.2-snippet-1.sh`](ch04/4.2-snippet-1.sh) | Command | 4.2 Prepare the Development Environment |
| [`4.2-snippet-2.sh`](ch04/4.2-snippet-2.sh) | Command | 4.2 Prepare the Development Environment |
| [`4.3-snippet-1.sh`](ch04/4.3-snippet-1.sh) | Command | 4.3 Authenticate to the Intended Workspace |
| [`4.4-snippet-1.sh`](ch04/4.4-snippet-1.sh) | Command | 4.4 Scaffold and Inspect the Project |
| [`4.4-snippet-2.sh`](ch04/4.4-snippet-2.sh) | Command | 4.4 Scaffold and Inspect the Project |
| [`listing-4.1-claims_data.py`](ch04/listing-4.1-claims_data.py) | 4.1 Listing 4.1 — claims_data.py | 4.5 Build a Synthetic Evidence Tool |
| [`listing-4.2-check_claims.py`](ch04/listing-4.2-check_claims.py) | 4.2 Listing 4.2 — check_claims.py | 4.6 Check the Tool without a Model |
| [`4.6-snippet-1.sh`](ch04/4.6-snippet-1.sh) | Command | 4.6 Check the Tool without a Model |
| [`4.7-snippet-1.sh`](ch04/4.7-snippet-1.sh) | Command | 4.7 Assemble the First Custom Agent |
| [`listing-4.3-first_agent-imports-and-builder.py`](ch04/listing-4.3-first_agent-imports-and-builder.py) | 4.3 Listing 4.3 — first_agent.py imports and builder | 4.7 Assemble the First Custom Agent |
| [`listing-4.4-first_agent-runner.py`](ch04/listing-4.4-first_agent-runner.py) | 4.4 Listing 4.4 — first_agent.py runner | 4.7 Assemble the First Custom Agent |
| [`4.8-snippet-1.sh`](ch04/4.8-snippet-1.sh) | Command | 4.8 Run the Custom Agent and Inspect Its Evidence |

## Chapter 5: Governed Enterprise Data: Unity Catalog, Permissions, and Business Context

| File | Listing | Section |
| --- | --- | --- |
| [`listing-5.1-development-source-table.sql`](ch05/listing-5.1-development-source-table.sql) | 5.1 Listing 5.1 — Development source table | 5.6 Lab Create Fictional Claims and a Curated View |
| [`listing-5.2-regional-context-view.sql`](ch05/listing-5.2-regional-context-view.sql) | 5.2 Listing 5.2 — Regional context view | 5.6 Lab Create Fictional Claims and a Curated View |
| [`listing-5.3-view-reader-grant-template.sql`](ch05/listing-5.3-view-reader-grant-template.sql) | 5.3 Listing 5.3 — View-reader grant template | 5.7 Grant and Verify Restricted Access |
| [`listing-5.4-identity-and-result-checks.sql`](ch05/listing-5.4-identity-and-result-checks.sql) | 5.4 Listing 5.4 — Identity and result checks | 5.7 Grant and Verify Restricted Access |
| [`listing-5.5-business-definition-comments.sql`](ch05/listing-5.5-business-definition-comments.sql) | 5.5 Listing 5.5 — Business-definition comments | 5.8 Supply Business Meaning alongside Authorized Data |

## Chapter 6: Document Intelligence and Retrieval: Turning Documents into Evidence

| File | Listing | Section |
| --- | --- | --- |
| [`listing-6.1-parse-a-small-development-collection.sql`](ch06/listing-6.1-parse-a-small-development-collection.sql) | 6.1 Listing 6.1 — Parse a small development collection | 6.3 Parse Layout Before Interpreting Meaning |
| [`listing-6.2-prepare-reviewed-parsing-output.sql`](ch06/listing-6.2-prepare-reviewed-parsing-output.sql) | 6.2 Listing 6.2 — Prepare reviewed parsing output | 6.4 Prepare Retrieval Units That Preserve Context |
| [`listing-6.3-query-an-existing-development-index.py`](ch06/listing-6.3-query-an-existing-development-index.py) | 6.3 Listing 6.3 — Query an existing development index | 6.5 Choose a Retrieval Strategy for the Question |
| [`listing-6.4-validate-citation-references-locally.py`](ch06/listing-6.4-validate-citation-references-locally.py) | 6.4 Listing 6.4 — Validate citation references locally | 6.7 Assemble Answers with Verifiable Citations |

## Chapter 7: Structured Data Reasoning: Genie, SQL, and Business Semantics

| File | Listing | Section |
| --- | --- | --- |
| [`listing-7.1-create-the-synthetic-snapshot.sql`](ch07/listing-7.1-create-the-synthetic-snapshot.sql) | 7.1 Listing 7.1 — Create the synthetic snapshot | 7.4 Lab Create a Small Claims Snapshot |
| [`listing-7.2-regional-overdue-counts-and-denominator.sql`](ch07/listing-7.2-regional-overdue-counts-and-denominator.sql) | 7.2 Listing 7.2 — Regional overdue counts and denominator | 7.5 Calculate the Metric with Reviewed SQL |
| [`listing-7.3-aggregate-payments-before-joining-claims.sql`](ch07/listing-7.3-aggregate-payments-before-joining-claims.sql) | 7.3 Listing 7.3 — Aggregate payments before joining claims | 7.5 Calculate the Metric with Reviewed SQL |
| [`listing-7.4-start-a-bounded-genie-conversation.py`](ch07/listing-7.4-start-a-bounded-genie-conversation.py) | 7.4 Listing 7.4 — Start a bounded Genie conversation | 7.7 Integrate Genie as an Analytical Tool |

## Chapter 8: Project One: Building an Insurance Claims Assistant

| File | Listing | Section |
| --- | --- | --- |
| [`listing-8.1-trusted-session-and-fictional-evidence.py`](ch08/listing-8.1-trusted-session-and-fictional-evidence.py) | 8.1 Listing 8.1 — Trusted session and fictional evidence | 8.4 Build the Local Fixtures and Tool Boundary |
| [`listing-8.2-a-bounded-fixture-adapter.py`](ch08/listing-8.2-a-bounded-fixture-adapter.py) | 8.2 Listing 8.2 — A bounded fixture adapter | 8.4 Build the Local Fixtures and Tool Boundary |
| [`listing-8.3-response-shape-and-freshness-check.py`](ch08/listing-8.3-response-shape-and-freshness-check.py) | 8.3 Listing 8.3 — Response shape and freshness check | 8.5 Validate Sources Before Applying the Rule |
| [`listing-8.4-check-policy-applicability-and-provenance.py`](ch08/listing-8.4-check-policy-applicability-and-provenance.py) | 8.4 Listing 8.4 — Check policy applicability and provenance | 8.5 Validate Sources Before Applying the Rule |
| [`listing-8.5-prepare-the-evidence-backed-outcome.py`](ch08/listing-8.5-prepare-the-evidence-backed-outcome.py) | 8.5 Listing 8.5 — Prepare the evidence-backed outcome | 8.6 Assemble the Review Packet |
| [`listing-8.6-run-the-successful-missing-document-path.py`](ch08/listing-8.6-run-the-successful-missing-document-path.py) | 8.6 Listing 8.6 — Run the successful missing-document path | 8.6 Assemble the Review Packet |
| [`listing-8.7-exercise-the-main-review-boundaries.py`](ch08/listing-8.7-exercise-the-main-review-boundaries.py) | 8.7 Listing 8.7 — Exercise the main review boundaries | 8.10 Test Success and Failure Paths |

## Chapter 9: Tools and Controlled Actions: APIs, MCP, and Execution Boundaries

| File | Listing | Section |
| --- | --- | --- |
| [`listing-9.1-a-narrow-mcp-tool-definition.json`](ch09/listing-9.1-a-narrow-mcp-tool-definition.json) | 9.1 Listing 9.1 — A narrow MCP tool definition | 9.4 Use MCP as a Tool Interface |
| [`listing-9.2-command-and-authorization-records.py`](ch09/listing-9.2-command-and-authorization-records.py) | 9.2 Listing 9.2 — Command and authorization records | 9.7 Lab Implement the Controlled Dispatch Boundary |
| [`listing-9.3-simulate-acceptance-followed-by-a-timeout.py`](ch09/listing-9.3-simulate-acceptance-followed-by-a-timeout.py) | 9.3 Listing 9.3 — Simulate acceptance followed by a timeout | 9.7 Lab Implement the Controlled Dispatch Boundary |
| [`listing-9.4-check-approval-and-execution-preconditions.py`](ch09/listing-9.4-check-approval-and-execution-preconditions.py) | 9.4 Listing 9.4 — Check approval and execution preconditions | 9.7 Lab Implement the Controlled Dispatch Boundary |
| [`listing-9.5-submit-once-and-reconcile-uncertain-outcomes.py`](ch09/listing-9.5-submit-once-and-reconcile-uncertain-outcomes.py) | 9.5 Listing 9.5 — Submit once and reconcile uncertain outcomes | 9.7 Lab Implement the Controlled Dispatch Boundary |
| [`listing-9.6-verify-lost-reply-recovery-and-duplicate-handling.py`](ch09/listing-9.6-verify-lost-reply-recovery-and-duplicate-handling.py) | 9.6 Listing 9.6 — Verify lost-reply recovery and duplicate handling | 9.7 Lab Implement the Controlled Dispatch Boundary |

## Chapter 10: Memory and Durable State: Context, Lakebase, and Persistence

| File | Listing | Section |
| --- | --- | --- |
| [`listing-10.1-persist-and-reload-a-development-conversation.py`](ch10/listing-10.1-persist-and-reload-a-development-conversation.py) | 10.1 Listing 10.1 — Persist and reload a development conversation | 10.3 Use Managed Sessions for Interaction Continuity |
| [`listing-10.2-save-and-recall-an-explicit-preference.py`](ch10/listing-10.2-save-and-recall-an-explicit-preference.py) | 10.2 Listing 10.2 — Save and recall an explicit preference | 10.4 Promote Selected Information into Long-Term Memory |
| [`listing-10.3-define-a-file-backed-checkpoint-store.py`](ch10/listing-10.3-define-a-file-backed-checkpoint-store.py) | 10.3 Listing 10.3 — Define a file-backed checkpoint store | 10.8 Lab Persist and Resume a Claims Run |
| [`listing-10.4-create-and-load-a-scoped-checkpoint.py`](ch10/listing-10.4-create-and-load-a-scoped-checkpoint.py) | 10.4 Listing 10.4 — Create and load a scoped checkpoint | 10.8 Lab Persist and Resume a Claims Run |
| [`listing-10.5-advance-with-a-conditional-update.py`](ch10/listing-10.5-advance-with-a-conditional-update.py) | 10.5 Listing 10.5 — Advance with a conditional update | 10.8 Lab Persist and Resume a Claims Run |
| [`listing-10.6-reopen-the-database-and-reject-a-stale-update.py`](ch10/listing-10.6-reopen-the-database-and-reject-a-stale-update.py) | 10.6 Listing 10.6 — Reopen the database and reject a stale update | 10.8 Lab Persist and Resume a Claims Run |

## Chapter 11: Reliable Orchestration: Recovery, Retries, and Long-Running Tasks

| File | Listing | Section |
| --- | --- | --- |
| [`listing-11.1-define-the-checkpoint-and-decision-types.py`](ch11/listing-11.1-define-the-checkpoint-and-decision-types.py) | 11.1 Listing 11.1 — Define the checkpoint and decision types | 11.6 Lab a Deterministic Recovery Planner |
| [`listing-11.2-select-one-allowed-next-action.py`](ch11/listing-11.2-select-one-allowed-next-action.py) | 11.2 Listing 11.2 — Select one allowed next action | 11.6 Lab a Deterministic Recovery Planner |
| [`listing-11.3-compute-a-bounded-retry-time.py`](ch11/listing-11.3-compute-a-bounded-retry-time.py) | 11.3 Listing 11.3 — Compute a bounded retry time | 11.6 Lab a Deterministic Recovery Planner |
| [`listing-11.4-test-restart-decisions-and-retry-limits.py`](ch11/listing-11.4-test-restart-decisions-and-retry-limits.py) | 11.4 Listing 11.4 — Test restart decisions and retry limits | 11.6 Lab a Deterministic Recovery Planner |

## Chapter 12: Human Approvals: Review, Authorization, and Operational Handoffs

| File | Listing | Section |
| --- | --- | --- |
| [`listing-12.1-define-a-trusted-actor-and-intent-digest.py`](ch12/listing-12.1-define-a-trusted-actor-and-intent-digest.py) | 12.1 Listing 12.1 — Define a trusted actor and intent digest | 12.6 Lab Record a Bounded Approval Decision |
| [`listing-12.2-create-a-local-decision-ledger.py`](ch12/listing-12.2-create-a-local-decision-ledger.py) | 12.2 Listing 12.2 — Create a local decision ledger | 12.6 Lab Record a Bounded Approval Decision |
| [`listing-12.3-validate-the-decision-against-the-stored-intent.py`](ch12/listing-12.3-validate-the-decision-against-the-stored-intent.py) | 12.3 Listing 12.3 — Validate the decision against the stored intent | 12.6 Lab Record a Bounded Approval Decision |
| [`listing-12.4-commit-the-decision-and-audit-event-together.py`](ch12/listing-12.4-commit-the-decision-and-audit-event-together.py) | 12.4 Listing 12.4 — Commit the decision and audit event together | 12.6 Lab Record a Bounded Approval Decision |
| [`listing-12.5-exercise-unsafe-requests-and-a-valid-decision.py`](ch12/listing-12.5-exercise-unsafe-requests-and-a-valid-decision.py) | 12.5 Listing 12.5 — Exercise unsafe requests and a valid decision | 12.6 Lab Record a Bounded Approval Decision |

## Chapter 13: Project Two: Building a Supply-Chain Exception Agent

| File | Listing | Section |
| --- | --- | --- |
| [`listing-13.1-define-the-scenario-and-time-parser.py`](ch13/listing-13.1-define-the-scenario-and-time-parser.py) | 13.1 Listing 13.1 — Define the scenario and time parser | 13.6 Lab Build the Planning Baseline |
| [`listing-13.2-create-a-versioned-source-bundle.py`](ch13/listing-13.2-create-a-versioned-source-bundle.py) | 13.2 Listing 13.2 — Create a versioned source bundle | 13.6 Lab Build the Planning Baseline |
| [`listing-13.3-calculate-the-named-candidate-plans.py`](ch13/listing-13.3-calculate-the-named-candidate-plans.py) | 13.3 Listing 13.3 — Calculate the named candidate plans | 13.6 Lab Build the Planning Baseline |
| [`listing-13.4-select-a-proposal-within-the-policy-ceiling.py`](ch13/listing-13.4-select-a-proposal-within-the-policy-ceiling.py) | 13.4 Listing 13.4 — Select a proposal within the policy ceiling | 13.6 Lab Build the Planning Baseline |
| [`listing-13.5-bind-the-proposed-actions-into-an-intent.py`](ch13/listing-13.5-bind-the-proposed-actions-into-an-intent.py) | 13.5 Listing 13.5 — Bind the proposed actions into an intent | 13.6 Lab Build the Planning Baseline |
| [`listing-13.6-test-arithmetic-and-decision-boundaries.py`](ch13/listing-13.6-test-arithmetic-and-decision-boundaries.py) | 13.6 Listing 13.6 — Test arithmetic and decision boundaries | 13.6 Lab Build the Planning Baseline |

## Chapter 14: Agent Evaluation with MLflow: Measuring Complete Task Success

| File | Listing | Section |
| --- | --- | --- |
| [`listing-14.1-define-fictional-evaluation-records.py`](ch14/listing-14.1-define-fictional-evaluation-records.py) | 14.1 Listing 14.1 — Define fictional evaluation records | 14.6 Lab Score Complete Task Contracts |
| [`listing-14.2-require-evidence-and-mandatory-checks.py`](ch14/listing-14.2-require-evidence-and-mandatory-checks.py) | 14.2 Listing 14.2 — Require evidence and mandatory checks | 14.6 Lab Score Complete Task Contracts |
| [`listing-14.3-test-the-evaluator-against-false-success.py`](ch14/listing-14.3-test-the-evaluator-against-false-success.py) | 14.3 Listing 14.3 — Test the evaluator against false success | 14.6 Lab Score Complete Task Contracts |
| [`listing-14.4-report-completion-and-total-cohort-cost.py`](ch14/listing-14.4-report-completion-and-total-cohort-cost.py) | 14.4 Listing 14.4 — Report completion and total cohort cost | 14.6 Lab Score Complete Task Contracts |
| [`listing-14.5-wrap-the-checks-as-mlflow-scorers.py`](ch14/listing-14.5-wrap-the-checks-as-mlflow-scorers.py) | 14.5 Listing 14.5 — Wrap the checks as MLflow scorers | 14.7 Connect the Evaluator to MLflow |
| [`listing-14.6-evaluate-the-frozen-observations-in-an-experiment.py`](ch14/listing-14.6-evaluate-the-frozen-observations-in-an-experiment.py) | 14.6 Listing 14.6 — Evaluate the frozen observations in an experiment | 14.7 Connect the Evaluator to MLflow |

## Chapter 15: Agent Security: Identity, Prompt Injection, and Data Protection

| File | Listing | Section |
| --- | --- | --- |
| [`listing-15.1-create-fictional-identities-and-protected-records.py`](ch15/listing-15.1-create-fictional-identities-and-protected-records.py) | 15.1 Listing 15.1 — Create fictional identities and protected records | 15.6 Lab Build a Restricted Retrieval Gateway |
| [`listing-15.2-authorize-and-project-a-claim-summary.py`](ch15/listing-15.2-authorize-and-project-a-claim-summary.py) | 15.2 Listing 15.2 — Authorize and project a claim summary | 15.6 Lab Build a Restricted Retrieval Gateway |
| [`listing-15.3-reject-unknown-tools-and-extra-arguments.py`](ch15/listing-15.3-reject-unknown-tools-and-extra-arguments.py) | 15.3 Listing 15.3 — Reject unknown tools and extra arguments | 15.6 Lab Build a Restricted Retrieval Gateway |
| [`listing-15.4-produce-audit-metadata-without-copying-the-proposal.py`](ch15/listing-15.4-produce-audit-metadata-without-copying-the-proposal.py) | 15.4 Listing 15.4 — Produce audit metadata without copying the proposal | 15.6 Lab Build a Restricted Retrieval Gateway |
| [`listing-15.5-exercise-unauthorized-proposals-and-data-projection.py`](ch15/listing-15.5-exercise-unauthorized-proposals-and-data-projection.py) | 15.5 Listing 15.5 — Exercise unauthorized proposals and data projection | 15.6 Lab Build a Restricted Retrieval Gateway |

## Chapter 16: Enterprise Governance: Accountability, Auditability, and Change Control

| File | Listing | Section |
| --- | --- | --- |
| [`listing-16.1-define-the-reviewed-configuration.py`](ch16/listing-16.1-define-the-reviewed-configuration.py) | 16.1 Listing 16.1 — Define the reviewed configuration | 16.6 Practical Example: Bind Review to a Release |
| [`listing-16.2-bind-evaluation-evidence-to-the-manifest.py`](ch16/listing-16.2-bind-evaluation-evidence-to-the-manifest.py) | 16.2 Listing 16.2 — Bind evaluation evidence to the manifest | 16.6 Practical Example: Bind Review to a Release |
| [`listing-16.3-check-completeness-and-release-thresholds.py`](ch16/listing-16.3-check-completeness-and-release-thresholds.py) | 16.3 Listing 16.3 — Check completeness and release thresholds | 16.6 Practical Example: Bind Review to a Release |
| [`listing-16.4-validate-current-reviewer-authority.py`](ch16/listing-16.4-validate-current-reviewer-authority.py) | 16.4 Listing 16.4 — Validate current reviewer authority | 16.6 Practical Example: Bind Review to a Release |
| [`listing-16.5-exercise-successful-and-blocked-releases.py`](ch16/listing-16.5-exercise-successful-and-blocked-releases.py) | 16.5 Listing 16.5 — Exercise successful and blocked releases | 16.6 Practical Example: Bind Review to a Release |

## Chapter 17: Production Deployment: Databricks Apps, CI/CD, and Release Management

| File | Listing | Section |
| --- | --- | --- |
| [`listing-17.1-databricks-yml-for-three-deployment-targets.yaml`](ch17/listing-17.1-databricks-yml-for-three-deployment-targets.yaml) | 17.1 Listing 17.1 — databricks.yml for three deployment targets | 17.4 Describe the Application with a Bundle |
| [`listing-17.2-validate-deploy-activate-and-inspect.sh`](ch17/listing-17.2-validate-deploy-activate-and-inspect.sh) | 17.2 Listing 17.2 — Validate, deploy, activate, and inspect | 17.6 Deploy Then Activate and Verify |
| [`listing-17.3-define-normalized-deployment-evidence.py`](ch17/listing-17.3-define-normalized-deployment-evidence.py) | 17.3 Listing 17.3 — Define normalized deployment evidence | 17.7 Practical Example Verify the Intended Release |
| [`listing-17.4-require-fresh-and-complete-verification.py`](ch17/listing-17.4-require-fresh-and-complete-verification.py) | 17.4 Listing 17.4 — Require fresh and complete verification | 17.7 Practical Example Verify the Intended Release |
| [`listing-17.5-test-healthy-stale-and-failed-observations.py`](ch17/listing-17.5-test-healthy-stale-and-failed-observations.py) | 17.5 Listing 17.5 — Test healthy, stale, and failed observations | 17.7 Practical Example Verify the Intended Release |

## Chapter 18: Operating Agents: Observability, Reliability, and Incident Response

| File | Listing | Section |
| --- | --- | --- |
| [`listing-18.1-inspect-recent-app-errors-in-persistent-telemetry.sql`](ch18/listing-18.1-inspect-recent-app-errors-in-persistent-telemetry.sql) | 18.1 Listing 18.1 — Inspect recent app errors in persistent telemetry | 18.3 Operate Databricks Apps and MLflow Together |
| [`listing-18.2-define-the-task-snapshot-and-validate-coverage.py`](ch18/listing-18.2-define-the-task-snapshot-and-validate-coverage.py) | 18.2 Listing 18.2 — Define the task snapshot and validate coverage | 18.6 Practical Example Calculate Task Reliability and Decide Attention |
| [`listing-18.3-count-overdue-and-late-tasks-in-the-denominator.py`](ch18/listing-18.3-count-overdue-and-late-tasks-in-the-denominator.py) | 18.3 Listing 18.3 — Count overdue and late tasks in the denominator | 18.6 Practical Example Calculate Task Reliability and Decide Attention |
| [`listing-18.4-keep-uncertainty-and-missing-monitoring-explicit.py`](ch18/listing-18.4-keep-uncertainty-and-missing-monitoring-explicit.py) | 18.4 Listing 18.4 — Keep uncertainty and missing monitoring explicit | 18.6 Practical Example Calculate Task Reliability and Decide Attention |
| [`listing-18.5-exercise-overdue-work-uncertainty-and-missing-records.py`](ch18/listing-18.5-exercise-overdue-work-uncertainty-and-missing-records.py) | 18.5 Listing 18.5 — Exercise overdue work, uncertainty, and missing records | 18.6 Practical Example Calculate Task Reliability and Decide Attention |

## Chapter 19: Agent Economics: Optimizing Cost per Completed Task

| File | Listing | Section |
| --- | --- | --- |
| [`listing-19.1-reconcile-tagged-usage-with-historical-list-prices.sql`](ch19/listing-19.1-reconcile-tagged-usage-with-historical-list-prices.sql) | 19.1 Listing 19.1 — Reconcile tagged usage with historical list prices | 19.4 Establish Cost Attribution on Databricks |
| [`listing-19.2-define-outcomes-and-cost-events.py`](ch19/listing-19.2-define-outcomes-and-cost-events.py) | 19.2 Listing 19.2 — Define outcomes and cost events | 19.7 Practical Example Compare Three Designs |
| [`listing-19.3-retain-all-costs-and-count-each-completed-task-once.py`](ch19/listing-19.3-retain-all-costs-and-count-each-completed-task-once.py) | 19.3 Listing 19.3 — Retain all costs and count each completed task once | 19.7 Practical Example Compare Three Designs |
| [`listing-19.4-construct-three-comparable-fictional-cohorts.py`](ch19/listing-19.4-construct-three-comparable-fictional-cohorts.py) | 19.4 Listing 19.4 — Construct three comparable fictional cohorts | 19.7 Practical Example Compare Three Designs |
| [`listing-19.5-check-economics-and-preserve-acceptance-gates.py`](ch19/listing-19.5-check-economics-and-preserve-acceptance-gates.py) | 19.5 Listing 19.5 — Check economics and preserve acceptance gates | 19.7 Practical Example Compare Three Designs |

## Chapter 20: Project Three: Building a Customer-Service Resolution Agent

| File | Listing | Section |
| --- | --- | --- |
| [`listing-20.1-define-trusted-case-evidence-and-policy.py`](ch20/listing-20.1-define-trusted-case-evidence-and-policy.py) | 20.1 Listing 20.1 — Define trusted case evidence and policy | 20.4 Implement the Local Resolution Kernel |
| [`listing-20.2-validate-a-candidate-and-reconstruct-its-authority.py`](ch20/listing-20.2-validate-a-candidate-and-reconstruct-its-authority.py) | 20.2 Listing 20.2 — Validate a candidate and reconstruct its authority | 20.4 Implement the Local Resolution Kernel |
| [`listing-20.3-simulate-an-independently-committed-payment-action.py`](ch20/listing-20.3-simulate-an-independently-committed-payment-action.py) | 20.3 Listing 20.3 — Simulate an independently committed payment action | 20.4 Implement the Local Resolution Kernel |
| [`listing-20.4-persist-intent-before-dispatch-and-avoid-automatic-resubmiss.py`](ch20/listing-20.4-persist-intent-before-dispatch-and-avoid-automatic-resubmiss.py) | 20.4 Listing 20.4 — Persist intent before dispatch and avoid automatic resubmission | 20.4 Implement the Local Resolution Kernel |
| [`listing-20.5-reconcile-without-creating-a-new-payment-request.py`](ch20/listing-20.5-reconcile-without-creating-a-new-payment-request.py) | 20.5 Listing 20.5 — Reconcile without creating a new payment request | 20.4 Implement the Local Resolution Kernel |
| [`listing-20.6-test-a-lost-acknowledgment-and-reopen-both-databases.py`](ch20/listing-20.6-test-a-lost-acknowledgment-and-reopen-both-databases.py) | 20.6 Listing 20.6 — Test a lost acknowledgment and reopen both databases | 20.4 Implement the Local Resolution Kernel |

## Chapter 21: Scaling Enterprise Adoption: Multi-Agent Systems and Reusable Patterns

| File | Listing | Section |
| --- | --- | --- |
| [`listing-21.1-pin-the-task-and-contribution-contracts.py`](ch21/listing-21.1-pin-the-task-and-contribution-contracts.py) | 21.1 Listing 21.1 — Pin the task and contribution contracts | 21.5 Worked Example: A Bounded Specialist Join |
| [`listing-21.2-validate-the-plan-before-dispatch.py`](ch21/listing-21.2-validate-the-plan-before-dispatch.py) | 21.2 Listing 21.2 — Validate the plan before dispatch | 21.5 Worked Example: A Bounded Specialist Join |
| [`listing-21.3-join-results-conservatively.py`](ch21/listing-21.3-join-results-conservatively.py) | 21.3 Listing 21.3 — Join results conservatively | 21.5 Worked Example: A Bounded Specialist Join |
| [`listing-21.4-exercise-successful-missing-and-unsafe-joins.py`](ch21/listing-21.4-exercise-successful-missing-and-unsafe-joins.py) | 21.4 Listing 21.4 — Exercise successful, missing, and unsafe joins | 21.5 Worked Example: A Bounded Specialist Join |
| [`listing-21.5-reject-invalid-dispatch-plans.py`](ch21/listing-21.5-reject-invalid-dispatch-plans.py) | 21.5 Listing 21.5 — Reject invalid dispatch plans | 21.5 Worked Example: A Bounded Specialist Join |
