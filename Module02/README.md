# Module 02 — Data Contracts and Legacy Schemas

## Learning goals

| What I should be able to do | Where to see it |
|---|---|
| Reconstruct an ER model with entities, keys and cardinalities. | [Legacy audit and diagram](er-audit.md) |
| Prove integrity defects with queries. | [Five defect queries](defect-queries.sql) and [observed rows](audit-results.txt) |
| Distinguish entities, attributes and relationships, and justify key choices. | [Four ER sketches](er-examples.md) and [key choices](er-audit.md) |
| Enforce a code-first contract. | [Pydantic and SQLAlchemy](contract.py) and [generated SQLite DDL](corrected-schema.sql) |
| Identify the business rules missing from the old schema. | [Requirements in the audit](er-audit.md#correct-business-requirements) |

[Professor’s module](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md) · [Reflection](../Reflections/ref02.md) · [Portfolio](../README.md)

## Tasks

| Professor’s task | Portfolio evidence |
|---|---|
| [A · Study in the pod](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md?plain=1#L70) | [Sources, questions and diagram examples](study-log.md) |
| [B · From words to a sketch](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md?plain=1#L82) | [Four ER sketches and a foreign-key example](er-examples.md) |
| [C · Explain and share](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md?plain=1#L95) | [Recorded university discussion](study-log.md). The Discord post is unconfirmed. |
| [1 · Reconstruct the model](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md?plain=1#L163) | [ER audit](er-audit.md) and [original tables](setup.sql) |
| [2 · Find the defects](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md?plain=1#L183) | [SQL](defect-queries.sql) and [actual rows](audit-results.txt) |
| [3 · Write the contract](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md?plain=1#L222) | [Validator and database checks](contract.py), [exported DDL](corrected-schema.sql) and [verification history](verification-notes.md) |

Optional exercises in the course brief: [4 · Inheritance](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md?plain=1#L299) · [5 · Mermaid round trip](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md?plain=1#L305).

## Reproduce the audit

```sh
sqlite3 Module02/legacy.db ".read Module02/setup.sql"
sqlite3 -header -column Module02/legacy.db ".read Module02/defect-queries.sql"
uv run python Module02/contract.py
```

The legacy database deliberately contains an orphan job for cnc-05 and two P-1003 rows. The corrected schema is a separate export. The contract test checks the serial prefix, rejects an orphan job and rejects negative and nonnumeric prices. The diagram shows the proposed technician table. The executable schema still stores the technician’s name on the job.
