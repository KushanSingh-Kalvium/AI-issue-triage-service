# Local AI Issue Triage Service

A production-style backend service built with FastAPI that performs first-pass triage of GitHub issues by classifying issue type, assigning priority, suggesting labels, and detecting possible duplicates.

This project is designed to demonstrate backend engineering skills with AI as a **supporting component**, not an autonomous decision-maker.

---

## Problem Statement

Open-source maintainers spend significant time manually triaging issues:
categorizing them, identifying critical bugs, and spotting duplicates.

Most AI demos ignore real workflow constraints and system concerns.

This service focuses on the **end-to-end backend workflow**:
- Accept issue data via an HTTP API
- Perform structured analysis
- Return machine-readable results
- Persist all inputs and outputs
- Provide observability for debugging and auditability

---

## Architecture Overview

``` md
Client (CLI / Script)
|
| POST /issues
v
FastAPI API Layer
|
|-- Input handling
|-- Request ID middleware
|
v
Triage Pipeline
|
|-- Issue type classification (rule-based, pluggable)
|-- Priority assignment (policy-driven rules)
|-- Label suggestion
|-- Embedding-based duplicate detection
|
v
PostgreSQL Database
|
|-- Issues
|-- Triage results
|-- Issue embeddings
```

Key design principle: **AI components are replaceable and constrained**, while system behavior remains deterministic and auditable.
---

## Tech Stack

- **Language:** Python
- **API Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **AI Components:**
  - Rule-based issue classifier (default)
  - Sentence-transformer embeddings for duplicate detection
- **Environment Config:** dotenv
- **Observability:** Structured logging + request IDs

---

## API Usage

### Endpoint

`POST /issues`

### Request Body

```json
{
  "title": "Crash on startup",
  "body": "App crashes when clicking login on Windows"
}
```

### Response

```json
{
  "issue_id": 1,
  "issue_type": "bug",
  "priority": "high",
  "labels": ["bug", "crash", "windows", "auth"],
  "possible_duplicates": [12]
}
```

Each response includes an `X-Request-ID` header for request-level tracing.

---

## Data Model

### `issues` Table

```
| Field      | Purpose             |
| ---------- | ------------------- |
| id         | Primary key         |
| title      | Issue title         |
| body       | Issue description   |
| created_at | Timestamp           |
```

### `triage_results` Table

```
| Field       | Purpose                    |
| ----------- | -------------------------- |
| issue_id    | Related issue              |
| issue_type  | bug / feature / docs       |
| priority    | low / medium / high        |
| labels      | Suggested labels (JSON)    |
| confidence  | Classification confidence  |
| created_at  | Timestamp                  |
```

### `issue_embeddings` Table

```
| Field      | Purpose                     |
| ---------- | --------------------------- |
| issue_id   | Related issue               |
| embedding  | Vector representation       |
| created_at | Timestamp                   |
```

All data is persisted to support auditing, reproducibility, and future analysis.

---

## AI Integration

1. Issue classification is rule-based by default for determinism
2. Classification logic is pluggable to allow future LLM integration
3. Embeddings are generated once per issue and reused
4. Duplicate detection uses cosine similarity with a conservative threshold

AI assists the workflow but does not make irreversible decisions.

---

## Observability

1. Each request is assigned a unique request ID
2. Request IDs are:
   1. Logged at request entry
   2. Logged at each pipeline stage
   3. Returned in response headers

This enables precise tracing and debugging of individual requests.

---

## Known Limitations

1. Local execution only
2. No GitHub API integration
3. No automatic issue labeling or actions
4. Duplicate detection is similarity-based and conservative
5. No database migrations (tables created on startup)

These constraints are intentional to keep the system predictable and focused.

---

## Future Improvements

1. Optional LLM-based issue classifier
2. Configurable priority policies
3. Alembic migrations
4. GitHub integration as an external consumer
5. Batch triage and historical analysis

---

## Summary

This project demonstrates how to build a production-style backend service that integrates AI responsibly, with emphasis on system design, persistence, and operational clarity rather than model novelty.
