# Reflection 04 — Integrity and edge triggers

The example I want to remember is the sensor sending the same file twice. The timestamp alone is too broad because two sensors can report at the same time. Using the sensor and timestamp together gives the reading an identity. The ten-row CSV left 11 readings after the first pass, including the initial row, and still 11 after the second. [Replay results](../Module04/results.txt)

The tricky part was learning what SQLite actually accepts. A temperature check can still accept NULL, and a STRICT REAL column can accept the text `'20'` by converting it. I would test both cases before saying a schema validates a reading. The same applies to alarms. A correction can take an existing vibration reading over the limit, so an insert trigger alone misses a real case. The test changes 1.4 to 2.8 and then replays 2.8. Exactly one new alarm is recorded. [Triggers](../Module04/triggers.sql)

AI helped prepare the lab. What I can check independently is the row count, the constraint error and the audit row with its old and new values. The saved timings come from a Linux verification run. Our pod used the same sensor schema. I have no recorded cross-pod feedback for Task B. [Study notes](../Module04/integrity-notes.md)
