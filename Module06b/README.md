# Module 06b — Polyglot Persistence and the Engine Decision

## Learning goals

| What I should be able to do | Where to see it |
|---|---|
| Validate and query JSON with json_extract, json_each and an expression index. | [JSON experiment](json_bench.py) and [plans](results.txt) |
| Evaluate a key-value lookup against SQLite. | [20,000-session benchmark](kv_compare.py) and [results](results.txt) |
| Explain ACID, BASE and CAP in the systems studied. | [Decision notes](engine-notes.md#acid-base-cap-in-this-portfolio) |
| Defend an engine choice with a measurement. | [Five workload decisions](engine-notes.md#one-page-engine-decision-record) |
| Explain the benefits and failure modes of a shared server. | [Classroom PostgreSQL notes](engine-notes.md) and [local contention test](local_boundary.py) |

[Professor’s module](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md) · [Reflection](../Reflections/ref06b.md) · [Portfolio](../README.md)

## Tasks

| Professor’s task | Portfolio evidence |
|---|---|
| [1 · Local versus remote](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md?plain=1#L57) | [Two-browser classroom observations](engine-notes.md) and [SQLite two-writer fallback](local_boundary.py) |
| [2 · Choose a data shape](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md?plain=1#L96) | [JSON index comparison](json_bench.py) and [contrasting plans](results.txt) |
| [3 · Decide and defend](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md?plain=1#L183) | [Engine decisions and peer-defence status](engine-notes.md) |
| [Homework · Key-value benchmark](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md?plain=1#L230) | [Implementation](kv_compare.py) and [measured output](results.txt) |
| [Homework · Project ticket](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md?plain=1#L280) | [Original calibration proposal](project-ticket.md) and [selected team project](../Module07/README.md) |
| [Reflection](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md?plain=1#L291) | [Personal log](../Reflections/ref06b.md) |

## Reproduce the local experiments

```sh
uv run python Module06b/run_module6b.py
```

The classroom record covers two browsers updating the shared PostgreSQL database and queries failing during the instructor’s outage. A later SELECT showed the count at 3. Those quick updates did not establish a PostgreSQL lock wait. The separate SQLite test held a transaction open, observed a blocked second writer and retried after commit. [Engine notes](engine-notes.md)

Hamed and I used the 20,000-session size in the course brief. Nassar tested 50,000. We can compare the lookup pattern and the decision to use SQLite, while absolute runtimes depend on both workload size and machine. [Nassar’s Module 6b](https://github.com/nassarrrrr/M.Nassar-HSBI-Database-Portofolio/tree/main/Module06b) · [Hamed’s Module 6b](https://github.com/mbahnasy426/Mohamed-Hamed/tree/main/Module06b)
