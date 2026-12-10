"""Measure the live RheinWerk station query and a disposable on-disk reporting copy."""
import argparse
from contextlib import closing
from pathlib import Path
import platform
import sqlite3
import statistics
import tempfile
from time import perf_counter

# The team generator records a start/finish only if it happened by cutoff.
LIVE = """
WITH stations(station) AS (VALUES ('preparation'), ('machining'), ('assembly'),
                                  ('inspection'), ('packing')),
work AS (
    SELECT p.shift_id, o.station, COUNT(o.finished_s) AS finished,
           SUM(o.started_s IS NULL) AS waiting,
           SUM(o.started_s IS NOT NULL AND o.finished_s IS NULL) AS active,
           SUM(COALESCE(o.started_s, s.duration_s) - o.arrived_s) AS wait_s,
           COUNT(*) AS arrivals
    FROM pilot.part AS p JOIN pilot.operation AS o USING (part_id)
    JOIN pilot.shift AS s USING (shift_id)
    WHERE p.shift_id = ?
    GROUP BY p.shift_id, o.station
)
SELECT s.shift_id, stations.station, COALESCE(w.finished, 0), COALESCE(w.waiting, 0),
       COALESCE(w.active, 0), COALESCE(w.wait_s, 0), COALESCE(w.arrivals, 0)
FROM pilot.shift AS s CROSS JOIN stations
LEFT JOIN work AS w ON w.shift_id = s.shift_id AND w.station = stations.station
WHERE s.shift_id = ? ORDER BY stations.station
"""
CACHED = """SELECT shift_id, station, finished, waiting, active, wait_s, arrivals
            FROM station_report WHERE shift_id = ? ORDER BY station"""


def timed(action):
    start = perf_counter()
    result = action()
    return result, (perf_counter() - start) * 1000


def compare(db, shift):
    def live():
        return db.execute(LIVE, (shift, shift)).fetchall()

    def cached():
        return db.execute(CACHED, (shift,)).fetchall()

    def refresh():
        with db:
            db.execute("DELETE FROM station_report WHERE shift_id = ?", (shift,))
            db.execute("INSERT INTO station_report " + LIVE, (shift, shift))

    expected = live()
    if not expected:
        raise SystemExit(f"Unknown shift: {shift}")
    reads = {"live": [], "copy": []}
    builds = []
    refresh()
    assert cached() == expected
    for i in range(7):
        _, cost = timed(refresh)
        builds.append(cost)
        order = [("live", live), ("copy", cached)]
        for label, fn in (order if i % 2 == 0 else reversed(order)):
            rows, cost = timed(fn)
            assert rows == expected, label
            reads[label].append(cost)
    print("Station       Finished  Waiting  In process  Avg wait (min)")
    for _, station, done, waiting, active, seconds, arrivals in expected:
        assert done + waiting + active == arrivals
        avg = f"{seconds / arrivals / 60:.2f}" if arrivals else "n/a"
        print(f"{station:12} {done:9} {waiting:8} {active:11} {avg:>15}")
    print(f"PASS: {len(expected)} identical rows after each of seven refreshes")
    for label, times in [*reads.items(), ("refresh incl. commit", builds)]:
        print(f"{label}: {statistics.median(times):.3f} ms median "
              f"(range {min(times):.3f}–{max(times):.3f})")
    for label, sql, args in [("Live plan", LIVE, (shift, shift)), ("Copy plan", CACHED, (shift,))]:
        print(label)
        for row in db.execute("EXPLAIN QUERY PLAN " + sql, args):
            print(" ", row[-1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="SQLite database produced by the team loader")
    parser.add_argument("--shift", default="pilot-01")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        with closing(sqlite3.connect(Path(work) / "report.db", uri=True)) as db:
            db.execute("ATTACH DATABASE ? AS pilot", (args.database.resolve().as_uri() + "?mode=ro",))
            db.execute("""CREATE TABLE station_report(
                shift_id TEXT, station TEXT, finished INTEGER, waiting INTEGER,
                active INTEGER, wait_s INTEGER, arrivals INTEGER,
                PRIMARY KEY (shift_id, station)) WITHOUT ROWID""")
            print(f"{platform.system()} | Python {platform.python_version()} | SQLite {sqlite3.sqlite_version}")
            print(f"Shift: {args.shift}")
            compare(db, args.shift)


if __name__ == "__main__":
    main()
