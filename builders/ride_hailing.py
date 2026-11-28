"""Practice data for a ride-hailing company in four cities.

Deterministic: the same seed gives the same rows on every supported Python version.

Four tables, a snapshot taken at the end of Sunday, December 6, 2043 (UTC):
  cities(city, utc_offset_hours)                     standard time all through the data
  drivers(driver_id, city, signup_date)
  driver_fleets(driver_id, fleet)                    a driver can belong to 0, 1 or 2 fleets
  trips(trip_id, driver_id, city, requested_at, distance_km, fare_cents, tip_cents, rating, status)
        requested_at is UTC, Mon Nov 9 00:00 to Sun Dec 6 23:59

Planted on purpose, so that a query which ignores them returns a plausible but wrong answer:
  1. requested_at is UTC: local evenings fall on the next UTC day (day boundary / time zone)
  2. fare per km: short trips cost more per km, so a ratio of totals and an average of per-trip ratios differ
  3. rating is NULL for about 35 to 60 percent of completed trips, and the rate differs by city
  4. driver_fleets is a many-to-many mapping: joining trips to it multiplies the trips of drivers in 2 fleets
  5. ties for 3rd place in completed trips in two cities (RANK vs ROW_NUMBER vs LIMIT 3)
"""
from __future__ import annotations

import datetime as dt
import math
import random
from pathlib import Path

from ._common import write_database

SEED = 20261206
START, END = dt.date(2043, 11, 9), dt.date(2043, 12, 6)
CITIES = {"Phoenix": -7, "Austin": -6, "Seattle": -8, "Boston": -5}
RATE_P = {"Phoenix": 0.40, "Austin": 0.72, "Seattle": 0.62, "Boston": 0.55}
RATE_MEAN = {"Phoenix": 4.85, "Austin": 4.60, "Seattle": 4.70, "Boston": 4.65}
# local hour weights, 0..23
HOUR_W = [3, 2, 1.5, 1, 1, 1.5, 3, 5, 6, 4, 3, 3.5, 4.5, 4, 3.5, 4, 5, 7, 8, 8, 8, 7, 6, 4.5]
DOW_W = [0.8, 0.8, 0.9, 1.0, 1.6, 1.9, 1.3]  # Mon..Sun in local time
BUSY_DAYS = (dt.date(2043, 11, 27), dt.date(2043, 11, 28), dt.date(2043, 11, 29))
FLEETS = ["Blue Cab Co", "Metro Rides", "Guild Drivers"]


def _poisson(rng, lam):
    limit, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= rng.random()
        if p <= limit:
            return k
        k += 1


def generate(seed: int = SEED):
    """Return (drivers, fleet rows, trip rows, the two drivers planted in two fleets)."""
    rng = random.Random(seed)
    drivers = []
    for ci, city in enumerate(CITIES):
        for j in range(30):
            drivers.append([1001 + ci * 100 + j, city, (dt.date(2042, 6, 1) + dt.timedelta(days=rng.randint(0, 460))).isoformat()])
    skill = {d[0]: rng.lognormvariate(0, 0.28) for d in drivers}
    quality = {d[0]: rng.gauss(0, 0.12) for d in drivers}

    window_start = dt.datetime.combine(START, dt.time(0))
    window_end = dt.datetime.combine(END + dt.timedelta(days=1), dt.time(0))
    trips = []
    for did, city, _ in drivers:
        off = CITIES[city]
        day = START - dt.timedelta(days=1)
        while day <= END + dt.timedelta(days=1):
            local_day = day  # local calendar day; the hours are converted to UTC below
            w = DOW_W[local_day.weekday()] * (1.35 if local_day in BUSY_DAYS else 1.0)
            for hour in range(24):
                for _ in range(_poisson(rng, 0.0285 * w * HOUR_W[hour] * skill[did])):
                    local = dt.datetime.combine(local_day, dt.time(hour, rng.randint(0, 59), rng.randint(0, 59)))
                    utc = local - dt.timedelta(hours=off)
                    if not (window_start <= utc < window_end):
                        continue
                    km = max(0.8, rng.lognormvariate(1.55, 0.6))
                    status = "cancelled" if rng.random() < 0.12 else "completed"
                    fare = tip = rating = None
                    if status == "completed":
                        fare = int(round((450 + 120 * km) * rng.uniform(0.92, 1.12)))
                        tip = int(round(fare * rng.choice([0.1, 0.15, 0.2]))) if rng.random() < 0.35 else None
                        if rng.random() < RATE_P[city]:
                            r = RATE_MEAN[city] + quality[did] + rng.gauss(0, 0.9)
                            rating = max(1, min(5, int(round(r + 0.35))))
                    trips.append([did, city, utc, km, fare, tip, rating, status])
            day += dt.timedelta(days=1)

    def completed_by_driver(city):
        c = {}
        for t in trips:
            if t[1] == city and t[7] == "completed":
                c[t[0]] = c.get(t[0], 0) + 1
        return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))

    # Plant 5: ties for 3rd place in completed trips in Austin and Boston.
    for city in ("Austin", "Boston"):
        ranked = completed_by_driver(city)
        (d3, n3), (_, n4) = ranked[2], ranked[3]
        drop = n3 - n4
        removed = 0
        for t in list(trips):
            if removed == drop:
                break
            if t[0] == d3 and t[7] == "completed":
                trips.remove(t)
                removed += 1
        ranked = completed_by_driver(city)
        if not (ranked[2][1] == ranked[3][1] and ranked[1][1] > ranked[2][1] > ranked[4][1]):
            raise RuntimeError("could not plant the tie for 3rd place in %s: change the seed" % city)

    # Plant 4: fleets. Some drivers are in 1 fleet, a few in 2. In Phoenix and Seattle a driver ranked 5th to 8th is
    # in 2 fleets, which doubles their trip count in a join and lifts them into the top 3.
    fleets = []
    in_two = []
    for city in ("Phoenix", "Seattle"):
        ranked = completed_by_driver(city)
        rival = ranked[2][1]
        cand = next(d for d, n in ranked[4:12] if 2 * n > ranked[0][1] * 1.02 and n < rival)
        in_two.append(cand)
    for did, city, _ in drivers:
        if did in in_two:
            fleets += [(did, FLEETS[0]), (did, FLEETS[1])]
        elif rng.random() < 0.35:
            fleets.append((did, rng.choice(FLEETS)))
        elif rng.random() < 0.04:
            fleets += [(did, FLEETS[1]), (did, FLEETS[2])]

    trips.sort(key=lambda t: t[2])
    rows = [(5000001 + i, t[0], t[1], t[2].strftime("%Y-%m-%d %H:%M:%S"), round(t[3], 2), t[4], t[5], t[6], t[7]) for i, t in enumerate(trips)]
    return drivers, fleets, rows, in_two


def build(out_dir: Path) -> str:
    """Write data.db into out_dir and return a one-line summary."""
    drivers, fleets, rows, in_two = generate()
    write_database(out_dir / "data.db", [
        ("cities", [("city", "TEXT"), ("utc_offset_hours", "INTEGER")], list(CITIES.items())),
        ("drivers", [("driver_id", "INTEGER"), ("city", "TEXT"), ("signup_date", "TEXT")], drivers),
        ("driver_fleets", [("driver_id", "INTEGER"), ("fleet", "TEXT")], fleets),
        ("trips", [("trip_id", "INTEGER"), ("driver_id", "INTEGER"), ("city", "TEXT"), ("requested_at", "TEXT"), ("distance_km", "REAL"),
                   ("fare_cents", "INTEGER"), ("tip_cents", "INTEGER"), ("rating", "INTEGER"), ("status", "TEXT")], rows),
    ])
    return "%d drivers, %d trips, %d fleet rows (two-fleet drivers planted: %s)" % (len(drivers), len(rows), len(fleets), ", ".join(map(str, in_two)))
