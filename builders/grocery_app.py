"""Practice files for a grocery delivery app, used by the pandas and statistics sessions.

Deterministic: the same seeds give the same rows on every supported Python version.

The CSVs in files/ are what the candidate's code reads (each run gets its own copy of that folder as its working
directory). data.db holds the same rows, one table per file and named after the file, only so the screen can show
each file's first rows.

Snapshot at the end of Nov 15, 2043:
  users.csv       user_id, signup_date, channel             everyone who signed up in September 2043
  visits.csv      user_id, visited_at                       each time one of them opened the app
  orders.csv      order_id, user_id, ordered_at, amount     each order they placed
  experiment.csv  user_id, group, minutes                   a separate test: average session length per user
  pilot.csv       user_id, group, spend                     a separate small pilot: two-week spend per user

Planted on purpose, so that an analysis which ignores them returns a plausible but wrong answer:
  - some users never opened the app (no rows in visits.csv) and more never ordered (no rows in orders.csv)
  - about 4% of order rows are loaded twice (exact duplicates, same order_id)
  - about 3% of orders have no amount
  - visited_at and ordered_at are text timestamps with a time of day; signup_date is a date
  - experiment.csv: treatment is about an eighth of the users and has a much larger spread, from a minority of
    very long sessions; both groups are right-skewed
  - orders.csv amounts have a heavy right tail (a few bulk orders); pilot.csv is small and skewed, with zeros
"""
from __future__ import annotations

import datetime as dt
import math
import random
from pathlib import Path

from ._common import write_csv, write_database

COHORT_SEED, EXPERIMENT_SEED, PILOT_SEED = 20261117, 4101, 4202
END = dt.date(2043, 11, 15)
CHANNELS = [("organic", 0.50), ("paid", 0.32), ("referral", 0.18)]
NEVER = {"organic": 0.08, "paid": 0.16, "referral": 0.05}                      # never opened the app
CURVE = {"organic": (0.25, 8, 0.04), "paid": (0.20, 6, 0.025), "referral": (0.30, 10, 0.06)}  # daily chance of a visit
ORDER_P = {"organic": 0.45, "paid": 0.35, "referral": 0.50}                    # chance a visit ends in an order
TS = "%Y-%m-%d %H:%M:%S"


def cohort(seed: int = COHORT_SEED):
    """users, visits and orders for the September 2043 signups. Returns (users, visits, order rows, duplicate count)."""
    r = random.Random(seed)

    def pick_channel():
        x, acc = r.random(), 0
        for name, p in CHANNELS:
            acc += p
            if x < acc:
                return name
        return CHANNELS[-1][0]

    signups = sorted(dt.date(2043, 9, 1) + dt.timedelta(days=r.randint(0, 29)) for _ in range(600))
    users = [(3001 + i, d, pick_channel()) for i, d in enumerate(signups)]
    visits, orders = [], []
    for uid, signup, channel in users:
        if r.random() < NEVER[channel]:
            continue
        a, tau, floor = CURVE[channel]
        for day in range((END - signup).days + 1):
            if day and r.random() > a * math.exp(-day / tau) + floor:
                continue
            for _ in range(r.choice([1, 1, 1, 2])):
                ts = dt.datetime.combine(signup + dt.timedelta(days=day), dt.time(r.randint(6, 23), r.randint(0, 59), r.randint(0, 59)))
                visits.append((uid, ts))
                if r.random() < ORDER_P[channel]:
                    amount = r.lognormvariate(math.log(36), 0.5)
                    if r.random() < 0.025:                      # a bulk order: the heavy right tail
                        amount *= r.uniform(4, 12)
                    orders.append([uid, ts + dt.timedelta(minutes=r.randint(3, 25), seconds=r.randint(0, 59)), round(amount, 2)])
    visits.sort(key=lambda v: (v[1], v[0]))
    orders.sort(key=lambda o: (o[1], o[0]))
    orders = [[800001 + i] + o for i, o in enumerate(orders)]
    # Missing amounts and double-loaded rows. The first ten orders are left alone so the preview rows on the screen are clean.
    later = orders[10:]
    for o in r.sample(later, int(len(orders) * 0.03)):
        o[3] = None
    dupes = [list(o) for o in r.sample(later, int(len(orders) * 0.04))]
    rows = sorted(orders + dupes, key=lambda o: (o[2], o[0]))
    return users, visits, rows, len(dupes)


def experiment(seed: int = EXPERIMENT_SEED):
    """Average session length per user in a test where about 1 user in 8 got the treatment."""
    r = random.Random(seed)
    ids = list(range(60001, 62001))
    r.shuffle(ids)
    rows = []
    for uid in ids:
        if r.random() < 0.125:
            long_tail = r.random() < 0.10                       # a minority of treatment users have very long sessions
            minutes = r.lognormvariate(math.log(20), 0.8) if long_tail else r.lognormvariate(math.log(9), 0.6)
            rows.append((uid, "treatment", max(0.5, round(minutes, 1))))
        else:
            rows.append((uid, "control", max(0.5, round(r.lognormvariate(math.log(9), 0.6), 1))))
    return rows


def pilot(seed: int = PILOT_SEED):
    """A small two-week pilot: spend per user, with zeros and a long right tail."""
    r = random.Random(seed)
    ids = list(range(9001, 9057))
    groups = ["treatment"] * 26 + ["control"] * 30
    r.shuffle(ids)
    r.shuffle(groups)
    rows = []
    for uid, group in zip(ids, groups):
        zero, mid = (0.20, 55) if group == "treatment" else (0.35, 38)
        spend = 0.0 if r.random() < zero else round(r.lognormvariate(math.log(mid), 0.8), 2)
        rows.append((uid, group, spend))
    return rows


def tables():
    """Every file as (file name, [(column, SQLite type, CSV number format or None), ...], rows)."""
    users, visits, orders, n_dupes = cohort()
    return [
        ("users.csv", [("user_id", "INTEGER", None), ("signup_date", "TEXT", None), ("channel", "TEXT", None)],
         [(u, d.isoformat(), c) for u, d, c in users]),
        ("visits.csv", [("user_id", "INTEGER", None), ("visited_at", "TEXT", None)],
         [(u, ts.strftime(TS)) for u, ts in visits]),
        ("orders.csv", [("order_id", "INTEGER", None), ("user_id", "INTEGER", None), ("ordered_at", "TEXT", None), ("amount", "REAL", "%.2f")],
         [(o, u, ts.strftime(TS), a) for o, u, ts, a in orders]),
        ("experiment.csv", [("user_id", "INTEGER", None), ("group", "TEXT", None), ("minutes", "REAL", "%.1f")], experiment()),
        ("pilot.csv", [("user_id", "INTEGER", None), ("group", "TEXT", None), ("spend", "REAL", "%.2f")], pilot()),
    ], n_dupes


def build(out_dir: Path) -> str:
    """Write files/*.csv and data.db into out_dir and return a one-line summary."""
    all_tables, n_dupes = tables()
    files = out_dir / "files"
    files.mkdir(parents=True, exist_ok=True)
    for name, cols, rows in all_tables:
        write_csv(files / name, [c[0] for c in cols],
                  [[None if v is None else (c[2] % v if c[2] else v) for v, c in zip(row, cols)] for row in rows])
    write_database(out_dir / "data.db", [(name, [(c[0], c[1]) for c in cols], rows) for name, cols, rows in all_tables])
    counts = {name: len(rows) for name, _, rows in all_tables}
    no_amount = sum(1 for row in all_tables[2][2] if row[3] is None)
    return "%d users, %d visits, %d order rows (%d of them duplicates, %d with no amount), %d experiment rows, %d pilot rows" % (
        counts["users.csv"], counts["visits.csv"], counts["orders.csv"], n_dupes, no_amount, counts["experiment.csv"], counts["pilot.csv"])
