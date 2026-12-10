# Module 06a — DuckDB and the Analytical Copy

## Learning goals

| What I should be able to do | Where to see it |
|---|---|
| Export SQLite history to Parquet reproducibly. | [Build](prepare.py), [export](to_parquet.py) and [count and total](results.txt) |
| Compare equivalent aggregates using interleaved runs and medians. | [Race](race.py) and [measurements](metrics.json) |
| Read EXPLAIN ANALYZE and identify the costly operation. | [Plan](plan.py) and [operator times](results.txt) |
| Measure a workload where SQLite wins. | [Single-row writes and lookups](boundary.py) and [indexed-day result](metrics.json) |
| Decide what to export and how to keep it fresh. | [Memo](memo.md) and [checked refresh](refresh.py) |

[Professor’s module](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md) · [Reflection](../Reflections/ref06a.md) · [Portfolio](../README.md)

## Tasks

| Professor’s task | Portfolio evidence |
|---|---|
| [1 · Build the history](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md?plain=1#L64) | [Build from Module 5](prepare.py) |
| [2 · Convert to Parquet](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md?plain=1#L138) | [Export and reconcile](to_parquet.py) |
| [3 · Race the engines](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md?plain=1#L189) | [Benchmark](race.py) and [five-run medians](metrics.json) |
| [4 · Read the plan](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md?plain=1#L262) | [DuckDB and SQLite plans](results.txt) |
| [5 · Find the boundary](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md?plain=1#L317) | [Equal-transaction write test and lookups](boundary.py) |
| [6 · Make the decision](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md?plain=1#L381) | [Measured recommendation](memo.md) |
| [7 · Homework](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md?plain=1#L469) | [Snappy versus zstd](compress.py), [refresh](refresh.py) and [two successful passes](results.txt) |

## Reproduce the analytical copy

```sh
uv run python Module06a/run_module6a.py
```

The runner rebuilds the Module 5 source if needed. The dashboard returned 350 groups and the monthly query returned 1,500 in both engines. In the recorded Linux run, DuckDB scanned four columns across 2 million rows. Its hash grouping reduced those rows to 350 and had the largest displayed operator time. Parallel operator times can exceed the elapsed query time. SQLite won the indexed single-day query. [Execution plans](results.txt) · [Decision memo](memo.md)
