"""Practice data for invoicing software that lets small businesses take card payments.

Deterministic: the same seed gives the same rows on every supported Python version.

Three tables, a snapshot taken at the end of Thursday, Nov 12, 2043:
  merchants(merchant_id, signup_date, segment)
  plan_history(merchant_id, plan, started_on)        one row each time a plan started
  transactions(txn_id, merchant_id, txn_at, amount, txn_type, status, card_type)

Planted on purpose, so that a query which ignores them returns a plausible but wrong answer:
  - merchants who upgraded have two plan_history rows (joins on merchant_id alone duplicate their transactions)
  - some merchants signed up before Oct 1 but have no approved activity in October
  - txn_at is a timestamp, signup and plan dates are dates
  - the loads for Oct 6, Oct 21 and Nov 3 ran twice (exact duplicate rows, same txn_id)
  - refunds are rows in transactions (negative amount, status approved)
  - card_type is NULL for about 12% of rows; from Oct 19 a new fraud rule declines far more of those
  - the last two days are still settling: status 'pending'
"""
from __future__ import annotations

import datetime as dt
import math
import random
from pathlib import Path

from ._common import write_database

SEED = 20261112
SNAP = dt.date(2043, 11, 12)
DATA_START = dt.date(2043, 9, 1)
FRAUD_RULE = dt.date(2043, 10, 19)
DUP_DAYS = {dt.date(2043, 10, 6), dt.date(2043, 10, 21), dt.date(2043, 11, 3)}
SEGMENTS = [("restaurant", .35), ("retail", .30), ("services", .20), ("online", .15)]
AVG_TICKET = {"restaurant": 38, "retail": 55, "services": 90, "online": 70}


def _pick(rng, pairs):
    r, a = rng.random(), 0
    for k, p in pairs:
        a += p
        if r < a:
            return k
    return pairs[-1][0]


def _poisson(rng, lam):
    limit, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= rng.random()
        if p <= limit:
            return k
        k += 1


def generate(seed: int = SEED):
    """Return (merchants, plans, transactions)."""
    rng = random.Random(seed)
    merchants, plans, txns = [], [], []
    tid = 700001
    for i in range(260):
        mid = 2001 + i
        if rng.random() < 0.70:
            signup = dt.date(2042, 3, 1) + dt.timedelta(days=rng.randint(0, 539))
        else:
            signup = dt.date(2043, 9, 1) + dt.timedelta(days=rng.randint(0, 70))
        seg = _pick(rng, SEGMENTS)
        merchants.append((mid, signup, seg))
        growth = rng.random() < 0.35
        dormant = signup < dt.date(2043, 10, 1) and rng.random() < (0.10 if growth else 0.20)
        plan0 = "growth" if growth else "starter"
        plans.append((mid, plan0, signup))
        if not growth and rng.random() < 0.30:
            up = signup + dt.timedelta(days=rng.randint(30, 400))
            if up < SNAP:
                plans.append((mid, "growth", up))
                growth = True
        rate = rng.lognormvariate(0.6, 0.7) * (1.8 if growth else 1.0)
        if dormant:
            # stopped processing during September (or never processed)
            stop = dt.date(2043, 9, 1) + dt.timedelta(days=rng.randint(-10, 25))
        else:
            stop = SNAP
        d = max(signup, DATA_START)
        while d <= min(stop, SNAP):
            lam = rate * (1.25 if d.weekday() >= 4 else 0.85)
            for _ in range(_poisson(rng, lam)):
                sec = rng.randint(7 * 3600, 22 * 3600 + 3599)
                at = dt.datetime.combine(d, dt.time()) + dt.timedelta(seconds=sec)
                card = None if rng.random() < 0.12 else rng.choice(["credit", "credit", "credit", "debit", "debit", "prepaid"])
                amt = round(rng.lognormvariate(math.log(AVG_TICKET[seg]), 0.6), 2)
                if rng.random() < 0.07:
                    row = (tid, mid, at, -amt, "refund", "approved", card)
                else:
                    if card is None:
                        p_ok = 0.55 if d >= FRAUD_RULE else 0.90
                    else:
                        p_ok = 0.94
                    status = "approved" if rng.random() < p_ok else "declined"
                    if d == SNAP and rng.random() < 0.60:
                        status = "pending"
                    elif d == SNAP - dt.timedelta(days=1) and rng.random() < 0.10:
                        status = "pending"
                    row = (tid, mid, at, amt, "sale", status, card)
                tid += 1
                txns.append(row)
                if d in DUP_DAYS:
                    txns.append(row)
            d += dt.timedelta(days=1)
    txns.sort(key=lambda r: (r[2], r[0]))
    return merchants, plans, txns


def build(out_dir: Path) -> str:
    """Write data.db into out_dir and return a one-line summary."""
    merchants, plans, txns = generate()
    write_database(out_dir / "data.db", [
        ("merchants", [("merchant_id", "INTEGER"), ("signup_date", "TEXT"), ("segment", "TEXT")],
         [(a, b.isoformat(), c) for a, b, c in merchants]),
        ("plan_history", [("merchant_id", "INTEGER"), ("plan", "TEXT"), ("started_on", "TEXT")],
         [(a, b, c.isoformat()) for a, b, c in plans]),
        ("transactions", [("txn_id", "INTEGER"), ("merchant_id", "INTEGER"), ("txn_at", "TEXT"), ("amount", "REAL"),
                          ("txn_type", "TEXT"), ("status", "TEXT"), ("card_type", "TEXT")],
         [(a, b, c.strftime("%Y-%m-%d %H:%M:%S"), d, e, f, g) for a, b, c, d, e, f, g in txns]),
    ])
    return "%d merchants, %d plan rows, %d transaction rows" % (len(merchants), len(plans), len(txns))
