# Module 07 — RheinWerk Final Project

## Learning goals

| What I should be able to do | Where to see it |
|---|---|
| Turn a stakeholder’s decision into a schema, a first query and an interface. | [Maya’s shift target](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/STORYLINE.md) and [team CLI](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/pilot/pilot.py) |
| Build reproducible ingestion with safe replay. | [Team pilot loader](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/pilot/pilot.py) and [replay proof](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/evidence/part-1/proof/replay.txt) |
| Use plans and timings to defend a performance decision. | [Live query versus reporting copy](station-results.txt). Mohamed owns the separate before/after index proof. |
| Enforce a domain rule and bind external inputs. | [Team quality schema](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/pilot/quality.sql) and [bound shift lookup](station_report.py) |
| Demonstrate the system and defend my own contribution. | [My assignment, slides 9–10](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/PROJECT-HUB.md) and [individual discussion notes](../Reflections/ref07.md) |

[Professor’s module](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md) · [Reflection](../Reflections/ref07.md) · [Portfolio](../README.md)

## Tasks

| Professor’s task | Portfolio evidence |
|---|---|
| [1 · Find the story](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md?plain=1#L32) | [RheinWerk storyline](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/STORYLINE.md) |
| [2 · Map the evidence](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md?plain=1#L45) | [Shared roles and targets](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/PROJECT-HUB.md) |
| [3 · Build the vertical slice](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md?plain=1#L51) | [Team CLI](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/pilot/pilot.py) and [my reporting comparison](station_report.py) |
| [4 · Prove and harden](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md?plain=1#L61) | [Plans, refresh timing and equality check](station-results.txt) |
| [5 · Rehearse and present](https://github.com/iotempire/iotempire-teaching/blob/c88e8b3d4c0652942e6c9b5e426c6260b6ed9769/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md?plain=1#L69) | [Team presentation material](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/tree/main/presentation) and [my discussion notes](../Reflections/ref07.md). Live defence and teammate confirmation are assessed at the fair. |

## My part · Slides 9–10

**Slide 9 — Normalized production records.** One row in `part` identifies a housing and its shift. One row in `operation` describes that housing at one station. One housing can visit several stations, so counting joined operation rows as housings would inflate production. Maya’s accepted count also requires passing inspection and finishing packing before cutoff. The team’s seed-42 baseline produced **293 accepted out of 600**. [Team baseline](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/expected-report-pilot-01.txt)

**Slide 10 — Live query and reporting copy.** The copy stores one row per (shift, station). It keeps total wait seconds and arrival count so a later report can recompute a weighted average. At machining, both versions found **373 finished, 226 waiting and one in process**, with **84.59 minutes** average wait across arrivals. Seven refreshes reproduced all five station rows. The recorded live read took **1.270 ms**, a copy read **0.011 ms**, and a refresh including commit **1.302 ms** (medians). For one read per shift I would use the live query. Repeated reads of a closed shift can share the copy. Neither approach changes the production count. [Results and plans](station-results.txt)

The previous presenter covers integrity and replay. My handoff to Mahmoud is the five verified rows and their grain, so his analytical export has a SQLite result to compare against. This reporting comparison runs from my portfolio against a read-only team database. The shared repository lists the assignment, and the final fair and team sign-off are still separate. [Team assignments](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/PROJECT-HUB.md)

## Reproduce from a fresh checkout

From this portfolio’s root, clone the team repository beside it. The commands below use the team revision against which the recorded numbers were verified.

```sh
git clone https://github.com/rheinwerk-dbs-team/rheinwerk-final-project.git ../rheinwerk-final-project
git -C ../rheinwerk-final-project checkout --detach 4e2568e3dcdb876da27e14c1deb203de41cd15bc
uv run python ../rheinwerk-final-project/pilot/pilot.py generate ../rheinwerk-final-project/my-pilot --seed 42
uv run python ../rheinwerk-final-project/pilot/pilot.py load ../rheinwerk-final-project/my-pilot ../rheinwerk-final-project/my-pilot/pilot.db
uv run python ../rheinwerk-final-project/pilot/pilot.py report ../rheinwerk-final-project/my-pilot/pilot.db
uv run python Module07/station_report.py ../rheinwerk-final-project/my-pilot/pilot.db
```

The test builds a temporary reporting database on disk and removes it after the comparison. The team’s published plan still lists the intervention trials as open. Its project hub supplies role assignments. The dated delivery plan, completed trials, final report and live demo evidence still need team records. [Team project hub](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/PROJECT-HUB.md)
