<p align="center">
  <a href="https://www.amazon.com/dp/B0HPWNDSDM"><img src="docs/images/cover.jpg" width="240" alt="Building Production Agentic Solutions on Databricks book cover"></a>
</p>

<h1 align="center">Building Production Agentic Solutions on Databricks</h1>

<p align="center">
  <b>Design, build and scale enterprise AI agents with confidence</b><br>
  Companion code for the book by <b>Khokan Sarkar</b><br>
  January 2027 edition · The Databricks Data and AI Engineering Series
</p>

<p align="center">
  <a href="https://www.amazon.com/dp/B0HPWNDSDM"><b>Kindle</b></a> ·
  <a href="https://www.amazon.com/dp/B0HPWDBSJT"><b>Paperback</b></a>
</p>

---

## About the book

A working agent demo is the easy part. Production is where agents fail: they read data they should not see, repeat a payment after a timeout, act on an approval that no longer applies, or cost more per completed task than the people they were meant to help.

This book shows how to design, build and operate enterprise AI agents on Databricks with Agent Bricks, Unity Catalog, Unity Gateway, MLflow, Databricks Apps and Lakebase. It covers 21 chapters in five sections, from task contracts and governed data to approvals, evaluation, security, release management, operations and agent economics.

## What you will build

- **Project One: an insurance claims assistant** (Chapter 8) that answers only from evidence the user is allowed to see, checks policy versions and freshness, and hands unresolved cases to a person
- **Project Two: a supply-chain exception agent** (Chapter 13) that calculates candidate recovery plans, stays within a policy cost ceiling and binds the chosen actions into an approvable intent
- **Project Three: a customer-service resolution agent** (Chapter 20) that persists intent before dispatch, survives a lost acknowledgment and reconciles without creating a second payment
- Supporting labs for controlled actions, durable checkpoints, retries, approval ledgers, complete-task evaluation, authorized retrieval, release governance, deployment checks, monitoring, cost per completed task and multi-agent coordination

## From the book

<p align="center">
  <img src="docs/images/figure-3.1-reference-architecture.png" width="760" alt="Figure 3.1 Reference component architecture"><br>
  <em>Figure 3.1 Reference component architecture: the orchestrator decides, the tool executor validates and authorizes, and identity checks apply at every boundary.</em>
</p>

<p align="center">
  <img src="docs/images/figure-9.2-controlled-dispatch-boundary.png" width="760" alt="Figure 9.2 The controlled dispatch boundary"><br>
  <em>Figure 9.2 The controlled dispatch boundary: the model passes only an action ID, and a timeout after submission is treated as an unknown outcome.</em>
</p>

<p align="center">
  <img src="docs/images/figure-20.1-customer-service-resolution-architecture.png" width="760" alt="Figure 20.1 Project Three architecture"><br>
  <em>Figure 20.1 Project Three: the customer-service resolution architecture.</em>
</p>

<p align="center">
  Get the book: <a href="https://www.amazon.com/dp/B0HPWNDSDM"><b>Kindle</b></a> ·
  <a href="https://www.amazon.com/dp/B0HPWDBSJT"><b>Paperback</b></a>
</p>

---

## What is here

| Folder | Contents |
| --- | --- |
| [`chapters/`](chapters) | All 101 code blocks from the book (93 numbered listings), one file each, exactly as printed. [`chapters/README.md`](chapters/README.md) is the index |
| [`labs/`](labs) | Each chapter's local listings joined in order into one runnable file, including the three projects, plus `run_all.py` |
| [`docs/images/`](docs/images) | Cover, three figures and the social preview |
| [`ERRATA.md`](ERRATA.md) | Corrections, what is not included and what has been tested |

## Requirements

- **Local labs:** Python 3.10 or later. The labs use only the standard library and fictional data, so there is nothing to install.
- **Databricks listings** (Chapters 4–7, 10.1–10.2, 14.5–14.6, 17.1–17.2, 18.1, 19.1): a Databricks workspace with Unity Catalog, plus the tools named in Chapter 4 (Databricks CLI, `uv`, Agent Bricks CLI) and the Python packages `databricks-sdk`, `databricks-langchain`, `langchain` and `mlflow`. Replace placeholders such as `<your-workspace-url>` with your own values; this repo contains no workspace addresses or credentials.

## Run the labs

```bash
git clone https://github.com/khokansarkar-books/databricks-production-agents-book.git
cd databricks-production-agents-book/labs
python run_all.py
```

Expected result: `16 of 16 labs passed`. Run one lab on its own with, for example, `python ch20_customer_service_resolution.py`.

Each lab writes only to a temporary folder (or to an in-memory SQLite database) and removes it when it finishes, so there is nothing to clean up. If you run the Databricks listings, delete the development catalog objects, experiments and app deployments you created when you are done, as each chapter describes.

## Enjoying the book?

If this book or its code helped you, please consider leaving a short, honest review on Amazon. Reviews help other engineers find the book and help keep the series up to date.

**[Write a review on Amazon](https://www.amazon.com/review/create-review?asin=B0HPWNDSDM)** · ⭐ Star this repository on GitHub

## On the website

- [Posts from this book](https://khokansarkar-books.github.io/books/databricks-production-agents/#posts): short, practical fixes for real problems

## Also in The Databricks Data and AI Engineering Series

- [The Data Architect's Guide to Databricks](https://www.amazon.com/dp/B0HCPJPNCR)
- [Databricks for Data Engineers](https://www.amazon.com/dp/B0HRVF55LK)
- [Building AI Agents on Databricks](https://www.amazon.com/dp/B0HRSRTC3T)
- [Mastering Databricks Unity Catalog](https://www.amazon.com/dp/B0HQQ1GY8Z)
- [Mastering Databricks Lakeflow](https://www.amazon.com/dp/B0GZ46MK6C)
- [Databricks AI/BI and Advanced Analytics](https://www.amazon.com/dp/B0HR22G39N)
- [Databricks Genie & Ontology](https://www.amazon.com/dp/B0HSLNZZGW)
- [Mastering Databricks Lakebase](https://www.amazon.com/dp/B0HV24RDYT)

[All books by Khokan Sarkar on Amazon](https://www.amazon.com/s?k=Khokan+Sarkar&i=stripbooks)

## Licence

The code in this repository is released under the [MIT License](LICENSE). The book text, diagrams, cover and everything in `docs/images/` are © Khokan Sarkar, all rights reserved.

Databricks, Unity Catalog, Agent Bricks, Lakebase and related names are trademarks of Databricks, Inc. This project is not affiliated with or endorsed by Databricks. All companies, people, claims, orders and cases in the examples are fictional.
