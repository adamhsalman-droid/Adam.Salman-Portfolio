# Embedded vs client/server databases — Module 1

## The trade-off

| | Embedded (SQLite) | Client/server (PostgreSQL/MySQL) |
| --- | --- | --- |
| Execution | Inside the application process | Independent server process |
| Setup | No separate database server | Server setup and connection credentials |
| Offline use | Local database file works offline | Client normally needs access to a running server |
| Concurrency | Many readers; one writer at a time | More suited to concurrent network clients |
| Typical scenario | One-machine CNC telemetry dashboard | Shared multi-user system |

For the three-machine telemetry exercise, embedded SQLite avoids running a dedicated DB server. Whether that is *faster* should be established by a fair measurement, not assumed.

## Observed SQLite workload

The saved [query-results.txt](query-results.txt) records a local SQLite database of **172,800 rows** and **10,526,720 bytes**, with real query times and an `EXPLAIN QUERY PLAN`. For example, a recorded run of the average-spindle-load query took **27.656 ms** on the original machine, with a full `SCAN readings`. This is one run, not a reliable benchmark or a comparison with a server.

## What changed when we used a server

The telemetry experiment shows that one local application could scan all 172,800 rows without a database service. Later in the course, two browsers updated the same PostgreSQL machine record and observed the shared counter at 3. When the instructor stopped the service, queries failed until restart. This is a practical reason to choose a server for shared writers and a local file for the single-machine dashboard. [Module 6b classroom observations](../Module06b/engine-notes.md)

## Timing comparison limit

The telemetry timings apply to the embedded SQLite run. The classroom PostgreSQL exercise used a different table, so its observations support the choice of deployment rather than a speed ranking. A like-for-like PostgreSQL telemetry timing is still open.

## Would the cloud cost money?

Running a cloud database would normally add hosting, operations and possibly network costs, paid by the company operating the CNC dashboard. **No actual cloud invoice or price comparison was measured** in this exercise. For one local dashboard and a weekly report, SQLite avoids the need to maintain a separate database server.
