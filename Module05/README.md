# Module 05 — Normalization and Denormalization

## Learning goals

| What I should be able to do | Where to see it |
|---|---|
| Identify functional dependencies and a candidate key. | [Job-part dependencies and diagrams](normalization-notes.md) |
| Explain which anomalies 1NF, 2NF and 3NF remove. | [Anomaly examples](normalization-notes.md) and [schema](setup.sql) |
| Choose a hot read to denormalize and predict the write cost. | [Reporting query](run_module5.py) and [decision memo](memo.md) |
| Measure latency, update cost and storage. | [Five-run medians, rows touched and storage](results.txt) |
| Defend a schema for a particular workload. | [Memo to operations](memo.md) and [RheinWerk application](../Module07/README.md) |

[Professor’s module](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md) · [Reflection](../Reflections/ref05.md) · [Portfolio](../README.md)

## Tasks

| Professor’s task | Portfolio evidence |
|---|---|
| [1 · Identify dependencies](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md?plain=1#L51) | [Candidate key and ER sketches](normalization-notes.md) |
| [2 · Cause the anomalies](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md?plain=1#L79) | [Three SQL examples](normalization-notes.md) and [observations](results.txt) |
| [3 · Build the 3NF database](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md?plain=1#L112) | [SQL setup](setup.sql) and [cardinality checks](results.txt) |
| [4 · Race the queries](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md?plain=1#L193) | [Interleaved benchmark](run_module5.py) and [actual plans](results.txt) |
| [5 · Price the writes and storage](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md?plain=1#L323) | [One row versus 4,000, page sizes and index experiment](results.txt) |
| [6 · Decide and defend](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md?plain=1#L361) | [Recommendation to Yasmin](memo.md) |
| [7 · Harvest and stretch](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md?plain=1#L371) | [Questions prepared for the pod](normalization-notes.md) and [independent-work reflection](../Reflections/ref05.md) |

## Reproduce the 200,000-row studio

```sh
uv run python Module05/run_module5.py
```

The script generates `Module05/normalize.db` on first use and reuses it on later runs. Keep it for Module 6a. Updating the machine site touches one row in the normalized database and 4,000 in the reporting copy. The benchmark rolls these changes back before the next module reads the data. I worked through the rounds independently after missing the live session. [Memo](memo.md)
