"""Practice data for a home-workout app that sells training plans.

Deterministic: the same seed gives the same rows on every supported Python version.

Two tables, as of the end of Sunday Nov 8, 2043:
  users(user_id, signup_date, channel, country)
  events(event_id, user_id, event_type, event_at, platform)
  event_type is app_open, workout_started, workout_completed or purchase. There is no signup event.

Planted on purpose, so that a query which ignores them returns a plausible but wrong answer:
  1. some users have no events at all
  2. signups run right up to the snapshot date, so the newest cohorts' week-1, week-2 and week-4 windows have not
     finished, and neither has the newest week's 7-day funnel window
  3. event_at is a timestamp and signup_date is a date
  4. rows that count a user twice: the loads for two days ran twice (every event on those days is in the table
     twice), and some users buy two plans in their first week
  5. step 3 without step 2, and steps out of order: some users buy a plan without ever completing a workout, some
     buy first and complete a workout later, and some completed a workout as a guest before the signup date
  6. purchases just outside the window: some users complete a workout in their first days and first buy on day 8
Also: the week of Sep 21 is a paid-social campaign. Those users open the app about as often as anyone and complete
far fewer workouts, so that cohort looks ordinary on "any event" and weak on "completed a workout".

The readout tables shown in the cohort-retention, funnel and basics sessions come from this build. If the seed or
anything below changes, those tables have to be recomputed.

The same rows are also written as CSV files (dataset "workout-app-files") for the Python drills, so the pandas
drills give the same numbers as the SQL drills.
"""
from __future__ import annotations

import datetime as dt
import math
import random
from pathlib import Path

from ._common import write_csv, write_database

SEED = 20261108

FIRST_MONDAY = dt.date(2043, 8, 31)
SNAPSHOT = dt.date(2043, 11, 8)  # a Sunday: ten whole signup weeks
COHORT_SIZES = [58, 64, 61, 92, 70, 66, 59, 63, 68, 57]
CAMPAIGN_WEEK = 3  # the week of Sep 21
RELOADED_DAYS = {dt.date(2043, 9, 29), dt.date(2043, 10, 12)}

CHANNEL_MIX = {
    False: [("organic", 0.45), ("paid_social", 0.22), ("referral", 0.18), ("partner", 0.15)],
    True: [("organic", 0.25), ("paid_social", 0.60), ("referral", 0.08), ("partner", 0.07)],
}
# "ghost" never opens the app. "opener" comes back to look (notifications) and rarely works out.
TIER_MIX = {
    "organic": [("ghost", 0.07), ("casual", 0.48), ("regular", 0.33), ("core", 0.12)],
    "referral": [("ghost", 0.05), ("casual", 0.40), ("regular", 0.38), ("core", 0.17)],
    "partner": [("ghost", 0.08), ("casual", 0.50), ("regular", 0.32), ("core", 0.10)],
    "paid_social": [("ghost", 0.14), ("opener", 0.52), ("casual", 0.20), ("regular", 0.11), ("core", 0.03)],
}
# Chance of being active on day d is a * exp(-d / tau) + floor. Then: chance an active day has a workout, chance the
# workout is completed, chance of buying a plan after the first completed workout.
TIERS = {
    "opener": (0.18, 18, 0.045, 0.20, 0.45, 0.05),
    "casual": (0.16, 7, 0.008, 0.50, 0.60, 0.12),
    "regular": (0.30, 16, 0.04, 0.65, 0.78, 0.38),
    "core": (0.50, 30, 0.18, 0.80, 0.90, 0.60),
}
BUY_DELAY = [0, 0, 0, 1, 1, 2, 2, 3, 4, 5, 6, 7, 9, 12, 16]  # days from first completed workout to a first purchase
COUNTRIES = ["US", "US", "US", "US", "GB", "CA", "DE", "AU", "BR", "MX"]
PLATFORMS = [("ios", 0.50), ("android", 0.32), ("web", 0.18)]

USER_COLUMNS = ["user_id", "signup_date", "channel", "country"]
EVENT_COLUMNS = ["event_id", "user_id", "event_type", "event_at", "platform"]


def _pick(rng, pairs):
    r, acc = rng.random(), 0.0
    for name, p in pairs:
        acc += p
        if r < acc:
            return name
    return pairs[-1][0]


def _add(user, day, seconds, kind):
    """Add one event `seconds` after midnight on day `day` (the signup day is day 0)."""
    midnight = dt.datetime.combine(user["signup"] + dt.timedelta(days=day), dt.time())
    user["events"].append((midnight + dt.timedelta(seconds=seconds), kind))


def _day_of(user, ts):
    return (ts.date() - user["signup"]).days


def _times(user, kind):
    return sorted(ts for ts, k in user["events"] if k == kind)


def _buy(rng, user, day, after=None):
    """A purchase on day `day`: a few minutes after `after` if given, otherwise at a random time, opening the app first."""
    if after is not None:
        user["events"].append((after + dt.timedelta(seconds=rng.randint(120, 1200)), "purchase"))
        return
    s = rng.randint(7 * 3600, 22 * 3600)
    _add(user, day, s - 120, "app_open")
    _add(user, day, s, "purchase")


def _make_users(rng):
    people = []
    for week, size in enumerate(COHORT_SIZES):
        for _ in range(size):
            signup = FIRST_MONDAY + dt.timedelta(days=7 * week + rng.randint(0, 6))
            channel = _pick(rng, CHANNEL_MIX[week == CAMPAIGN_WEEK])
            people.append((signup, channel, rng.choice(COUNTRIES), _pick(rng, TIER_MIX[channel])))
    people.sort(key=lambda p: p[0])
    return [
        {"user_id": 30001 + i, "signup": s, "channel": c, "country": k, "tier": t, "events": []}
        for i, (s, c, k, t) in enumerate(people)
    ]


def _natural_events(rng, user):
    if user["tier"] == "ghost":
        return
    a, tau, floor, p_start, p_done, p_buy = TIERS[user["tier"]]
    last = (SNAPSHOT - user["signup"]).days
    for d in range(last + 1):
        if rng.random() > (0.92 if d == 0 else a * math.exp(-d / tau) + floor):
            continue
        t = rng.randint(6 * 3600, 22 * 3600 + 1800)
        _add(user, d, t, "app_open")
        if rng.random() < p_start:
            t += rng.randint(60, 360)
            _add(user, d, t, "workout_started")
            if rng.random() < p_done:
                _add(user, d, t + rng.randint(12 * 60, 45 * 60), "workout_completed")
        if rng.random() < 0.12:
            _add(user, d, min(t + rng.randint(3600, 5 * 3600), 86399), "app_open")
    done = _times(user, "workout_completed")
    if done and rng.random() < p_buy:
        first = _day_of(user, done[0])
        d = first + rng.choice(BUY_DELAY)
        if d <= last:
            _buy(rng, user, d, after=done[0] if d == first else None)
            again = d + rng.randint(8, 25)  # a second plan, later
            if rng.random() < 0.22 and again <= last:
                _buy(rng, user, again)


def _plant(rng, users):
    """The cases the funnel question is about. Each user is used for at most one of them."""
    used = set()

    def take(n, ok):
        pool = [u for u in users if u["user_id"] not in used and u["events"] and ok(u)]
        if len(pool) < n:
            raise RuntimeError("not enough users for a planted case: %d of %d" % (len(pool), n))
        chosen = rng.sample(pool, n)
        used.update(u["user_id"] for u in chosen)
        return chosen

    def closed(u, days=7):  # the user has had this many whole days after signup
        return u["signup"] <= SNAPSHOT - dt.timedelta(days=days)

    def first_done_day(u):
        done = _times(u, "workout_completed")
        return _day_of(u, done[0]) if done else None

    def bought(u):
        return bool(_times(u, "purchase"))

    counts = {}

    # A. Bought a plan in the first days and never completed a workout.
    for u in take(12, lambda u: closed(u) and first_done_day(u) is None and not bought(u)):
        _buy(rng, u, rng.randint(0, 2))
    counts["bought, never completed a workout"] = 12

    # B. Bought first, completed a first workout later. Both inside days 0 to 7.
    for u in take(10, lambda u: closed(u) and not bought(u) and first_done_day(u) is not None and 2 <= first_done_day(u) <= 6):
        _buy(rng, u, rng.randint(0, first_done_day(u) - 1))
    counts["bought before the first completed workout"] = 10

    # C. A guest workout one or two days before the account was created, and no completed workout on days 0 to 7.
    #    Not in the first signup week, so the first rows of the table look ordinary. Three of them also buy.
    def no_early_workout(u):
        return all(not 0 <= _day_of(u, ts) <= 7 for ts in _times(u, "workout_completed"))

    guests = take(9, lambda u: closed(u) and u["signup"] >= FIRST_MONDAY + dt.timedelta(days=7) and not bought(u) and no_early_workout(u))
    for i, u in enumerate(guests):
        t = rng.randint(8 * 3600, 20 * 3600)
        d = -rng.randint(1, 2)
        _add(u, d, t, "app_open")
        _add(u, d, t + 150, "workout_started")
        _add(u, d, t + 150 + rng.randint(12 * 60, 30 * 60), "workout_completed")
        if i < 3:
            _buy(rng, u, rng.randint(0, 3))
    counts["guest workout before the signup date"] = 9

    # D. Completed a workout on day 1 to 5, first purchase on day 8: inside 7 days of activating, outside 7 days of signing up.
    for u in take(7, lambda u: closed(u, 8) and not bought(u) and first_done_day(u) is not None and 1 <= first_done_day(u) <= 5):
        _buy(rng, u, 8)
    counts["first purchase on day 8"] = 7

    # E. A second purchase inside days 0 to 7, for users who already bought after activating.
    def one_early_purchase(u):
        days = [_day_of(u, ts) for ts in _times(u, "purchase")]
        return len(days) == 1 and days[0] <= 5 and first_done_day(u) is not None and first_done_day(u) <= days[0]

    for u in take(8, lambda u: closed(u) and one_early_purchase(u)):
        _buy(rng, u, rng.randint(_day_of(u, _times(u, "purchase")[0]) + 1, 7))
    counts["second purchase inside days 0 to 7"] = 8
    return counts


def generate(seed: int = SEED):
    """Return (user rows, event rows, summary). Rows are tuples in the column order of the two tables."""
    rng = random.Random(seed)
    users = _make_users(rng)
    for u in users:
        _natural_events(rng, u)
    planted = _plant(rng, users)

    events = []
    for u in users:
        main = _pick(rng, PLATFORMS)
        for ts, kind in u["events"]:
            r = rng.random()
            platform = None if r < 0.03 else main if r < 0.92 else rng.choice(["ios", "android", "web"])
            events.append((ts, u["user_id"], kind, platform))
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    events = [(700001 + i,) + e for i, e in enumerate(events)]

    # Loaded one day at a time. On two days the load ran twice, so that day's rows are in the table twice.
    rows, copies = [], 0
    for day in sorted({e[1].date() for e in events}):
        batch = [e for e in events if e[1].date() == day]
        rows += batch
        if day in RELOADED_DAYS:
            rows += batch
            copies += len(batch)

    user_rows = [(u["user_id"], u["signup"].isoformat(), u["channel"], u["country"]) for u in users]
    event_rows = [(i, uid, kind, ts.strftime("%Y-%m-%d %H:%M:%S"), p) for i, ts, uid, kind, p in rows]
    silent = sum(1 for u in users if not u["events"])
    summary = "%d users (%d with no events), %d event rows (%d of them loaded twice); planted: %s" % (
        len(users), silent, len(rows), copies, "; ".join("%d users %s" % (n, name) for name, n in planted.items()))
    return user_rows, event_rows, summary


def build(out_dir: Path) -> str:
    """Write data.db (tables users and events) into out_dir and return a one-line summary."""
    user_rows, event_rows, summary = generate()
    write_database(out_dir / "data.db", [
        ("users", [("user_id", "INTEGER"), ("signup_date", "TEXT"), ("channel", "TEXT"), ("country", "TEXT")], user_rows),
        ("events", [("event_id", "INTEGER"), ("user_id", "INTEGER"), ("event_type", "TEXT"), ("event_at", "TEXT"), ("platform", "TEXT")], event_rows),
    ])
    return summary


def build_files(out_dir: Path) -> str:
    """Write the same rows as files/users.csv and files/events.csv, plus a data.db whose tables are named after the
    files (the screen reads the first rows of each file from it)."""
    user_rows, event_rows, _ = generate()
    files = out_dir / "files"
    files.mkdir(parents=True, exist_ok=True)
    write_csv(files / "users.csv", USER_COLUMNS, user_rows)
    write_csv(files / "events.csv", EVENT_COLUMNS, event_rows)
    write_database(out_dir / "data.db", [
        ("users.csv", [(c, "") for c in USER_COLUMNS], user_rows),
        ("events.csv", [(c, "") for c in EVENT_COLUMNS], event_rows),
    ])
    return "users.csv (%d rows) and events.csv (%d rows), same rows as workout-app" % (len(user_rows), len(event_rows))
