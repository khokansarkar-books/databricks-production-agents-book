# Errata and test notes

For *Building Production Agentic Solutions on Databricks*, January 2027 edition.

## Corrections to printed listings

None so far. If you find a problem in a listing, please open an issue with the listing number and what you saw.

## Added in this repository (not printed in the book)

- `labs/`: each chapter's local listings joined in book order, so a chapter runs as one file. The listing code is unchanged; only a short heading per listing and, where a chapter's last listing prints nothing, a final "checks passed" line were added.
- `labs/run_all.py`: runs every local lab in a temporary folder and reports the results.
- `labs/ch04_first_agent/`: Listings 4.1 and 4.2 saved under the file names the book uses (`claims_data.py`, `check_claims.py`).

## What has been tested

Tested on 26 December 2026 with Python 3.13, standard library only:

| Lab | Listings | Result |
| --- | --- | --- |
| Chapter 4 synthetic claims check | 4.1–4.2 | Pass |
| Citation reference check | 6.4 | Pass |
| Project One: claims assistant | 8.1–8.7 | Pass |
| Controlled actions | 9.2–9.6 | Pass |
| Durable checkpoints | 10.3–10.6 | Pass |
| Recovery planner | 11.1–11.4 | Pass |
| Approval ledger | 12.1–12.5 | Pass |
| Project Two: supply-chain exception agent | 13.1–13.6 | Pass |
| Task-success evaluator | 14.1–14.4 | Pass |
| Retrieval gateway | 15.1–15.5 | Pass |
| Release governance | 16.1–16.5 | Pass |
| Deployment verification | 17.3–17.5 | Pass |
| Operational monitoring | 18.2–18.5 | Pass |
| Agent economics | 19.2–19.5 | Pass |
| Project Three: customer-service resolution agent | 20.1–20.6 | Pass |
| Multi-agent coordination | 21.1–21.5 | Pass |

Every Python listing in `chapters/` also parses without syntax errors, the JSON in Listing 9.1 parses, and the bundle YAML in Listing 17.1 parses.

## Not tested in a Databricks workspace

These listings need a Databricks workspace and have **not** yet been run against one:

- Chapter 4: CLI setup commands and the first agent (Listings 4.3–4.4)
- Chapter 5: Unity Catalog tables, views, grants and comments (Listings 5.1–5.5)
- Chapter 6: document parsing and AI Search queries (Listings 6.1–6.3; 6.4 is local)
- Chapter 7: Genie and SQL (Listings 7.1–7.4)
- Chapter 10: managed memory (Listings 10.1–10.2)
- Chapter 14: MLflow scorers and evaluation (Listings 14.5–14.6)
- Chapter 17: bundle deployment (Listings 17.1–17.2)
- Chapter 18: app telemetry query (Listing 18.1)
- Chapter 19: usage and list-price reconciliation (Listing 19.1)

Several of these use Beta or Public Preview features; the book labels each one's release status as of December 2026, and APIs may change.

## Not included

The book's manuscript, ebook and print files are not in this repository.
