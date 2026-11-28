"""Practice data for a study-help chat app: users and their chat sessions.

Deterministic: the same seed gives the same rows on every supported Python version.

Two tables, as of the end of Nov 15, 2043:
  users(user_id, signup_date, plan, country)
  sessions(session_id, user_id, started_at, messages, device)

Planted on purpose, so that a query which ignores them returns a plausible but wrong answer:
  - about 4% of session rows are loaded twice (exact duplicates, same session_id)
  - some users never opened the app (no sessions at all)
  - some sessions have messages = 0
  - a tie for 3rd place in October messages on the standard plan
  - one free-plan user who only reaches the top 3 if duplicate rows are counted
"""
from __future__ import annotations

import datetime as dt
import math
import random
from pathlib import Path

from ._common import write_database

SEED = 20261115
START, END = dt.date(2043, 9, 1), dt.date(2043, 11, 15)
PLANS = [("free", 0.58), ("standard", 0.30), ("premium", 0.12)]
NEVER = {"free": 0.12, "standard": 0.06, "premium": 0.05}
CURVE = {"free": (0.30, 12, 0.04), "standard": (0.42, 20, 0.10), "premium": (0.48, 25, 0.15)}
MEAN_MSG = {"free": 5, "standard": 9, "premium": 12}
COUNTRIES = ["US", "US", "US", "US", "GB", "CA", "DE", "IN", "BR", "AU"]
DEVICES = ["web", "web", "web", "ios", "ios", "android", None]


def generate(seed: int = SEED):
    """Return (users, session rows, number of duplicate rows)."""
    rng = random.Random(seed)

    def pick_plan():
        r, acc = rng.random(), 0
        for name, p in PLANS:
            acc += p
            if r < acc:
                return name
        return PLANS[-1][0]

    signups = sorted(START + dt.timedelta(days=rng.randint(0, 74)) for _ in range(420))
    users = [(1001 + i, d, pick_plan(), rng.choice(COUNTRIES)) for i, d in enumerate(signups)]
    sessions, sid = [], 500001
    for uid, signup, plan, _ in users:
        if rng.random() < NEVER[plan]:
            continue
        a, tau, floor = CURVE[plan]
        for day in range((END - signup).days + 1):
            if day and rng.random() > a * math.exp(-day / tau) + floor:
                continue
            for _ in range(rng.choice([1, 1, 1, 2, 2, 3])):
                ts = dt.datetime.combine(signup + dt.timedelta(days=day), dt.time(rng.randint(6, 23), rng.randint(0, 59), rng.randint(0, 59)))
                msgs = 0 if rng.random() < 0.12 else 1 + int(rng.expovariate(1 / MEAN_MSG[plan]))
                sessions.append([sid, uid, ts, msgs, rng.choice(DEVICES)])
                sid += 1
    plan_of = {u[0]: u[2] for u in users}

    def october_totals(rows):
        tot = {}
        for _, uid, ts, msgs, _ in rows:
            if ts.month == 10:
                tot[uid] = tot.get(uid, 0) + msgs
        return tot

    def ranked(rows, plan):
        return sorted(((t, u) for u, t in october_totals(rows).items() if plan_of[u] == plan), reverse=True)

    # Plant 1: a tie for 3rd place on the standard plan (the 4th user's total is raised to match the 3rd).
    standard = ranked(sessions, "standard")
    (t3, _), (t4, u4) = standard[2], standard[3]
    row = next(s for s in sessions if s[1] == u4 and s[2].month == 10)
    row[3] += t3 - t4

    # Random double-loads: 4% of rows appear twice. Keep them away from the top of each October ranking so
    # the only ranking that changes when duplicates are counted is the planted one below.
    protected = {u for plan, _ in PLANS for _, u in ranked(sessions, plan)[:8]}
    dupes = [list(s) for s in rng.sample(sessions, int(len(sessions) * 0.04)) if s[1] not in protected]

    # Plant 2: the 5th free-plan user gets enough double-loaded October sessions to look like 2nd-3rd place.
    free = ranked(sessions, "free")
    t3, (t5, u5) = free[2][0], free[4]
    extra, gain = [], 0
    for s in sorted((s for s in sessions if s[1] == u5 and s[2].month == 10), key=lambda s: -s[3]):
        if t5 + gain > t3 + 3:
            break
        extra.append(list(s))
        gain += s[3]
    dupes += extra

    rows = sorted(sessions + dupes, key=lambda s: (s[2], s[0]))
    return users, rows, len(dupes)


def build(out_dir: Path) -> str:
    """Write data.db into out_dir and return a one-line summary."""
    users, rows, n_dupes = generate()
    write_database(out_dir / "data.db", [
        ("users", [("user_id", "INTEGER"), ("signup_date", "TEXT"), ("plan", "TEXT"), ("country", "TEXT")],
         [(u, d.isoformat(), p, c) for u, d, p, c in users]),
        ("sessions", [("session_id", "INTEGER"), ("user_id", "INTEGER"), ("started_at", "TEXT"), ("messages", "INTEGER"), ("device", "TEXT")],
         [(s, u, ts.strftime("%Y-%m-%d %H:%M:%S"), m, dev) for s, u, ts, m, dev in rows]),
    ])
    return "%d users, %d session rows (%d of them duplicates)" % (len(users), len(rows), n_dupes)
