# Module 04 — Integrity, Constraints and Edge Triggers

## Learning goals

| What I should be able to do | Where to see it |
|---|---|
| Apply PK, FK, UNIQUE, CHECK, NOT NULL and STRICT typing. | [Schema](setup.sql) and [rejected statements](results.txt) |
| Calculate a derived value inside SQLite. | [Generated column](setup.sql) and [sample calculation](results.txt) |
| Use triggers to enforce domain rules and keep an audit trail. | [Alarm and audit triggers](triggers.sql) |
| Replay an ingest safely with UPSERT. | [Loader](ingest.py) and [double-run proof](results.txt) |
| Explain embedded read permissions and server roles. | [Access comparison](integrity-notes.md) and [read-only test](results.txt) |

[Professor’s module](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md) · [Reflection](../Reflections/ref04.md) · [Portfolio](../README.md)

## Tasks

| Professor’s task | Portfolio evidence |
|---|---|
| [A · Test weak and strict tables](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md?plain=1#L64) | [Study notes](integrity-notes.md) and [accepted and rejected rows](results.txt) |
| [B · Share with another pod](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md?plain=1#L78) | [Discussion topic and status](integrity-notes.md#pod-study-task-b-status) |
| [1 · Prove the constraints](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md?plain=1#L119) | [Setup](setup.sql) and [actual errors](results.txt) |
| [2 · Replay the CSV](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md?plain=1#L140) | [Source readings](readings.csv), [loader](ingest.py) and [row counts](results.txt) |
| [3 · Alarms and audit](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md?plain=1#L161) | [Trigger definitions](triggers.sql) and [cost and correction checks](results.txt) |
| [4 · Access control](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md?plain=1#L213) | [Read-only connection and view](run_module4.py) and [comparison with PostgreSQL](integrity-notes.md) |
| [5 · Optional view trigger](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md?plain=1#L238) | [INSTEAD OF test](run_module4.py) and [output](results.txt) |

## Reproduce the edge database

```sh
uv run python Module04/run_module4.py
```

Loading the ten CSV readings twice left 11 rows including the initial reading. Correcting a vibration reading from 1.4 to 2.8 raised one additional alarm. Replaying 2.8 again produced no extra alarm or audit row. The course’s generated column multiplies value by interval. That number has units of joules only for an input measured in watts. [Recorded checks](results.txt)
