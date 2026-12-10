# Reflection 06b — Polyglot Persistence & the Decision

## What I learned

Different storage shapes solve different problems. JSON fields let vendors add attributes without a table migration, while SQLite's `CHECK(json_valid(meta))` still enforces a useful contract. An expression index depends on the exact expression: two queries can return the same 334 matching devices while one uses an index and the other scans the whole table.

## What I compared

The prepared 20,000-session experiment implements both a Python `shelve` store and a SQLite primary-key table. In the separate Linux execution environment, reads were close (0.080 s vs 0.075 s), while batched SQLite writes were much faster than per-key shelve assignments (0.022 s vs 11.153 s). The Python `shelve` backend was `dbm.sqlite3`. Those numbers are **not measurements from my own computer** and the write transaction shapes are not identical. SQLite can also group sessions by a city filter with SQL; shelve needs Python iteration.

The permitted local two-writer fallback demonstrated a SQLite write lock. I subsequently connected to the instructor's PostgreSQL pgweb server as `pod15`, queried and updated the shared `machine` table from two browsers, and observed that queries failed while the instructor stopped the database and worked again after restart. I did not verify a held transaction causing another PostgreSQL writer to wait.

## How this connects to earlier modules

Module 4 gave me replay-safe ingestion, constraints and transactions. Module 5 quantified the trade-off between normalized data and a denormalized report copy. Module 6a prepared a Parquet/DuckDB analytics workflow. Module 6b makes the choices explicit in a decision record: SQLite for writes/JSON/session lookups; checked Parquet + DuckDB for long reports based on the [Module 6a measurements](../Module06a/metrics.json); a server only when network concurrency requirements justify its overhead.

## What was difficult / what comes next

The hardest detail was seeing why `meta ->> 'vendor'` ignores an index created on `json_extract(meta, '$.vendor')` even though both return the same vendor. I also need to distinguish ACID transactions, a stale derived copy, and CAP's actual distributed-system partition problem, rather than calling every cache BASE.

The question I would take to the peer defence is whether the faster write time mostly came from putting all the SQLite writes in one transaction. That exchange is still unrecorded. My calibration ticket was an early proposal. The team later chose [RheinWerk](../Module07/README.md).

**Process note:** Scripts and explanatory drafts were prepared with AI assistance and checked in a separate test environment; this reflection distinguishes reproducible work from unobserved classroom activities.

Source: [Official Module 6b](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md).
