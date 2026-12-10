# Adam Salman · HSBI Databases Portfolio

My database coursework follows one question from the CNC exercises to the RheinWerk project: which records do we trust, and how do we turn them into a report someone can act on? Each module opens with the learning goals and links to the professor’s tasks, my evidence and the corresponding reflection.

| Module | An example to open | Reflection |
|---|---|---|
| [01 · Local-first foundations](Module01/README.md) | [The night-shift filter that changed the ranking](module-01/task-07-ai-verification.md) | [01](Reflections/ref01.md) |
| [02 · Contracts and legacy schemas](Module02/README.md) | [Five defects in the maintenance data](Module02/er-audit.md) | [02](Reflections/ref02.md) |
| [03 · SQL and query profiling](Module03/README.md) | [An index helps a single-day lookup and barely helps the annual report](Module03/results.txt) | [03](Reflections/ref03.md) |
| [04 · Integrity and triggers](Module04/README.md) | [Replay the CSV, correct a reading and check the alarm](Module04/results.txt) | [04](Reflections/ref04.md) |
| [05 · Normalization](Module05/README.md) | [The cost of changing one machine’s site](Module05/memo.md) | [05](Reflections/ref05.md) |
| [06a · Analytical DuckDB](Module06a/README.md) | [SQLite and DuckDB on the same two million rows](Module06a/memo.md) | [06a](Reflections/ref06a.md) |
| [06b · Polyglot persistence](Module06b/README.md) | [PostgreSQL classroom observations and engine decisions](Module06b/engine-notes.md) | [06b](Reflections/ref06b.md) |
| [07 · RheinWerk final project](Module07/README.md) | [My Part 5, slides 9–10 · live station query versus reporting copy](Module07/station-results.txt) | [07](Reflections/ref07.md) |

## Task Pod

Adam Salman, Mohamed Nassar and Mohamed Hamed worked as the lab pod. In Module 1, Nassar led Tasks 1–4, Hamed led Task 5, and I led Tasks 6–7. All three portfolios use the maintenance, warehouse and telemetry exercises. The lab benchmarks in this portfolio identify the environment where they ran. My final-project team and my assigned part are listed separately in the RheinWerk project hub.

[Nassar’s portfolio](https://github.com/nassarrrrr/M.Nassar-HSBI-Database-Portofolio) · [Hamed’s portfolio](https://github.com/mbahnasy426/Mohamed-Hamed) · [RheinWerk team and roles](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/PROJECT-HUB.md)

## Reproduce the labs

Run `uv sync --locked` from this repository, then use the command in the relevant module. Module 6a uses the SQLite report generated in Module 5. Module 7 uses the team’s pilot and includes commands for a fresh checkout. The recorded December benchmark runs used Linux and the locked course packages.

[Professor’s module index](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/00-index.md) · [Assessment and grade scale](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md#assessment-project-work-20-points) · [Reflection index](Reflections/README.md)
