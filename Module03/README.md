# Module 03 — SQL Verification and Query Profiling

## Learning goals

| What I should be able to do | Where to see it |
|---|---|
| Build joins, grouped reports, subqueries and window functions. | [City revenue](llm_query.sql) and [three late-order queries](stretcher_queries.sql) |
| Read SCAN, SEARCH, covering indexes and temporary B-trees. | [Query plans](results.txt) and [study notes](sql-notes.md) |
| Benchmark an index and explain when it helps. | [Benchmark](bench.py) and [measured medians](results.txt) |
| Verify AI-assisted SQL, including edge cases. | [Known-answer test and date boundary](run_module3.py) |
| Protect a lookup with bound parameters and explain the risk of concatenation. | [Bound-name regression](run_module3.py) and [study notes](sql-notes.md) |

[Professor’s module](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md) · [Reflection](../Reflections/ref03.md) · [Portfolio](../README.md)

## Tasks

| Professor’s task | Portfolio evidence |
|---|---|
| [A · Plan safari](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md?plain=1#L117) | [Predictions and actual plans](results.txt) |
| [B · Algebra check](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md?plain=1#L130) | [Technician selection](algebra.md) |
| [C · Compare with another pod](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md?plain=1#L136) | [Questions and exchange status](sql-notes.md) |
| [1 · Check the AI query](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md?plain=1#L219) | [Query](llm_query.sql) and [reference and hand-calculated checks](run_module3.py) |
| [2 · Benchmark indexes](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md?plain=1#L249) | [Benchmark code](bench.py) and [plans and timings](results.txt) |
| [3 · Protect the customer lookup](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md?plain=1#L300) | [Quoted-name and unknown-name checks](results.txt) and [implementation](injection_demo.py) |
| [4 · Translate SQL into algebra](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md?plain=1#L339) | [City revenue derivation](algebra.md) |
| [5 · Optional query rewrites](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md?plain=1#L343) | [Three late-order reports](stretcher_queries.sql) and [equality check](results.txt) |

## Reproduce the warehouse

```sh
uv run python Module03/run_module3.py
```

The runner rebuilds the synthetic warehouse. One buyer with two order lines worth 32.50 tests distinct customer counts. A line from 1 January 2026 must stay out of the 2025 report. The date index took the single-day lookup from 2.331 ms to 0.072 ms in this run. The annual dashboard still needed most of the data. [Full results](results.txt)
