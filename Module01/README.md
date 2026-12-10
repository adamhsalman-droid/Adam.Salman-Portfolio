# Module 01 — Introduction and Local-First Foundations

## Learning goals

| What I should be able to do | Where to see it |
|---|---|
| Explain challenge-based learning, project work and how module evidence earns points. | [Course assessment](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md) and [reflection](../Reflections/ref01.md) |
| Maintain a personal portfolio and keep generated data and secrets out of Git. | [Portfolio](../README.md) and [ignore rules](../.gitignore) |
| Reproduce the Python and database toolchain with uv. | [Lockfile](../uv.lock) and [original version check](../module-01/uv-check-output.txt) |
| Explain embedded and client/server operation using observations and measurements. | [Local telemetry measurements and server observations](../module-01/local-first-comparison.md) |
| Load measurements and query them with bound parameters. | [Loader](../module-01/load_telemetry.py) and [parameterized lookup](../module-01/parameter-demo.py) |
| Check an AI-written query against the wording and the data. | [Night-shift boundary test](../module-01/night-shift-results.txt) |

[Professor’s module](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md) · [Reflection](../Reflections/ref01.md) · [Portfolio](../README.md)

## Tasks

| Professor’s task | Portfolio evidence |
|---|---|
| [1 · Form the pod and create the portfolio](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L102) | [Pod members](../README.md#task-pod) and [ignore rules](../.gitignore) |
| [2 · Git and Markdown](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L175) | [Contribution split](../module-01/README.md) and [portfolio history](https://github.com/adamhsalman-droid/Adam.Salman-Portfolio/commits/main/) |
| [3 · Install the toolchain](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L185) | [Environment check](../uv-check.py) and [output](../module-01/uv-check-output.txt) |
| [4 · Explore the SQLite shell](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L288) | [Shell session](../module-01/shell-tour.txt) and [SQL dump](../module-01/tour.sql) |
| [5 · SQL Island](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L375) | [Game notes](../module-01/sql-island.md) and [pod screenshot](../module-01/sql-island-progress.png) |
| [6 · Load and query telemetry](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L390) | [Generator](../module-01/generate_telemetry.py), [parameterized query](../module-01/parameter-demo.py) and [original results](../module-01/query-results.txt) |
| [7 · Verify the AI query](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L517) | [Original answer and correction](../module-01/task-07-ai-verification.md) and [test run](../module-01/night-shift-results.txt) |

Optional exercises in the course brief: [8 · Datasette](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L534) · [9 · SQLite shell](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L545) · [10 · Datasette API](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L557) · [11 · Datasette Lite and sqlite-utils](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md?plain=1#L569).

## Pod work and reproduction

Nassar led Tasks 1–4, Hamed took the lead on SQL Island, and I worked on telemetry and the AI query. The original filter put cnc-03 first. Including the whole 18:00–06:00 shift put cnc-02 first, with 28,800 readings per machine. [Hamed’s contribution record](https://github.com/mbahnasy426/Mohamed-Hamed/blob/main/Module01/README.md)

From the repository root:

```sh
uv sync --locked
uv run python uv-check.py
uv run python module-01/generate_telemetry.py
uv run python module-01/load_telemetry.py
uv run python module-01/query_telemetry.py
uv run python module-01/parameter-demo.py
```
