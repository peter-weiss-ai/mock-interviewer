"""Practice data for an online kitchen and home goods store that opened in January 2043.

Deterministic: the same seed gives the same rows on every supported Python version.

Five tables, as of the end of Oct 31, 2043:
  customers(customer_id, signup_date, country)
  orders(order_id, customer_id, order_date)
  order_items(order_id, product_id, quantity, unit_price)
  products(product_id, product_name, category)
  profile_updates(update_id, customer_id, updated_at, email, city, newsletter, source, loaded_at)

Planted on purpose, so that a query which ignores them returns a plausible but wrong answer:
  - 12 customers placed two orders on the same day
  - a tie for 3rd place in revenue in one category
  - four products have no category (NULL)
  - profile_updates: about 4% of rows were loaded twice by the same run (identical in every column)
  - profile_updates: about 3% were picked up again by the next hourly run (identical except loaded_at)
  - profile_updates: 7 customers whose two most recent updates carry the same updated_at and differ in content
Not planted, but they matter: customers with no orders, and customers with exactly one order.
The four order tables have no duplicate rows. Every email address is made up and uses an example domain.
"""
from __future__ import annotations

import datetime as dt
import math
import random
from pathlib import Path

from ._common import write_database

SEED = 20261031
OPEN, LAST_SIGNUP, END = dt.date(2043, 1, 5), dt.date(2043, 10, 20), dt.date(2043, 10, 31)
END_TS = dt.datetime(2043, 10, 31, 23, 59, 59)
N_CUSTOMERS = 380

CITIES = {
    "US": ["Austin", "Phoenix", "Portland", "Chicago", "Atlanta", "Seattle", "Boston"],
    "CA": ["Toronto", "Vancouver", "Calgary"],
    "GB": ["London", "Leeds", "Bristol"],
    "AU": ["Sydney", "Melbourne", "Perth"],
    "DE": ["Berlin", "Hamburg", "Munich"],
}
COUNTRY_PICK = ["US"] * 6 + ["CA"] * 2 + ["GB"] * 2 + ["AU", "DE"]
FIRST = ["ava", "ben", "chloe", "dev", "elena", "finn", "grace", "hugo", "isla", "jonas", "kira", "leo", "maya", "nico",
         "olive", "pablo", "quinn", "rosa", "sam", "tessa", "umar", "vera", "will", "xena", "yusuf", "zoe"]
LAST = ["adler", "brooks", "castro", "dunn", "ellis", "fischer", "grant", "hale", "ito", "jensen", "klein", "lopez",
        "marsh", "novak", "ortiz", "price", "quist", "reyes", "stone", "tran", "ueda", "vance", "wolfe", "young"]

# Prices are whole or half dollars, so sums are exact in floating point and a tie is a real tie.
CATALOG = {
    "Cookware": [("Cast iron skillet", 45), ("Stainless saucepan", 38), ("Nonstick frying pan", 32), ("Dutch oven", 89),
                 ("Sheet pan set", 24), ("Stockpot", 55), ("Carbon steel wok", 42)],
    "Coffee & Tea": [("Pour-over dripper", 22), ("Burr grinder", 65), ("Gooseneck kettle", 48), ("French press", 30),
                     ("Milk frother", 18), ("Tea infuser", 9.5), ("Insulated mug", 16)],
    "Knives & Tools": [("Chef's knife", 60), ("Paring knife", 15), ("Bread knife", 28), ("Cutting board", 35),
                       ("Kitchen shears", 14), ("Balloon whisk", 8.5), ("Silicone spatula set", 12)],
    "Storage": [("Glass container set", 36), ("Spice jars (12)", 20), ("Bread box", 34), ("Pantry bins (3)", 26),
                ("Beeswax wraps", 14), ("Vacuum sealer", 75), ("Lunch box", 18)],
    "Tableware": [("Dinner plates (4)", 40), ("Cereal bowls (4)", 28), ("Linen napkins (6)", 22), ("Water glasses (6)", 24),
                  ("Serving platter", 32), ("Flatware set", 58), ("Salad bowl", 30)],
}
UNCATEGORIZED = [("Apron", 28), ("Oven mitts (pair)", 16), ("Tea towels (3)", 14), ("Canvas tote", 12)]
TIE_ORDER = ["Coffee & Tea", "Storage", "Tableware", "Knives & Tools", "Cookware"]


def _fmt(ts):
    return ts.strftime("%Y-%m-%d %H:%M:%S")


def _build_orders(rng, customers):
    """Orders as [order_id, customer_id, date], plus the ids of the same-day add-on orders."""
    raw = []  # [customer_id, date, is_addon]
    for cid, signup, _ in customers:
        if rng.random() < 0.07:  # signed up, never bought
            continue
        d, n = signup + dt.timedelta(days=rng.randint(0, 6)), 0
        while d <= END and n < 14:
            raw.append([cid, d, 0])
            n += 1
            if rng.random() > 0.80:
                break
            d += dt.timedelta(days=1 + int(rng.expovariate(1 / 26)))  # at least a day apart

    # Plant: 12 customers come back the same day for something they forgot (10 with a history, 2 with one order).
    by_c = {}
    for o in raw:
        by_c.setdefault(o[0], []).append(o)
    multi = sorted(c for c, v in by_c.items() if len(v) >= 2)
    single = sorted(c for c, v in by_c.items() if len(v) == 1)
    for c in rng.sample(multi, 10) + rng.sample(single, 2):
        raw.append([c, rng.choice(by_c[c])[1], 1])

    rng.shuffle(raw)
    raw.sort(key=lambda o: (o[1], o[2]))  # ids rise with the date; a same-day add-on order comes after the first
    orders = [[50001 + i, cid, d] for i, (cid, d, _) in enumerate(raw)]
    addon = {50001 + i for i, o in enumerate(raw) if o[2]}
    return orders, addon


def _build_items(rng, orders, addon, pids, weights):
    """Order lines as [order_id, product_id, quantity]."""
    items = []
    for oid, _, _ in orders:
        n = 1 if oid in addon else rng.choice([1, 1, 1, 2, 2, 2, 3, 3, 4])
        chosen = []
        while len(chosen) < n:
            p = rng.choices(pids, weights=weights)[0]
            if p not in chosen:
                chosen.append(p)
        for p in chosen:
            items.append([oid, p, rng.choice([1, 1, 1, 1, 2, 2, 3])])
    return items


def _plant_tie(rng, items, products):
    """Make the 3rd and 4th products of one category earn exactly the same revenue. Returns the category."""
    half = {pid: int(round(price * 2)) for pid, _, _, price in products}  # price in half dollars
    cat_of = {pid: cat for pid, _, cat, _ in products}

    def revenue():
        rev = {pid: 0 for pid in half}
        for _, p, q in items:
            rev[p] += q * half[p]
        return rev

    def shift(pid, units):
        lines = [it for it in items if it[1] == pid]
        for _ in range(abs(units)):
            if units > 0:
                rng.choice([it for it in lines if it[2] < 4] or lines)[2] += 1
            else:
                rng.choice([it for it in lines if it[2] > 1])[2] -= 1

    rev = revenue()
    cat = None
    for cat in TIE_ORDER:
        ranked = sorted((p for p in half if cat_of[p] == cat), key=lambda p: (-rev[p], p))
        a, b = ranked[2], ranked[3]
        step = half[a] * half[b] // math.gcd(half[a], half[b])
        best = None
        for k in range(rev[a] // step - 2, rev[a] // step + 3):
            target = k * step
            if not rev[ranked[4]] < target < rev[ranked[1]]:
                continue
            da, db = (target - rev[a]) // half[a], (target - rev[b]) // half[b]
            if best is None or abs(da) + abs(db) < best[0]:
                best = (abs(da) + abs(db), da, db)
        if best and best[0] <= 14:
            shift(a, best[1])
            shift(b, best[2])
            break
    else:
        raise RuntimeError("could not plant the revenue tie: change the seed")

    # Check: exactly one tie among the top four of any category (the uncategorized group included), at 3rd place.
    rev, ties = revenue(), []
    for c in list(CATALOG) + [None]:
        ranked = sorted((p for p in half if cat_of[p] == c), key=lambda p: -rev[p])
        ties += [(c, i + 1) for i in range(min(4, len(ranked) - 1)) if rev[ranked[i]] == rev[ranked[i + 1]]]
    if ties != [(cat, 3)]:
        raise RuntimeError("expected exactly one planted tie, found %r" % (ties,))
    return cat


def _build_profiles(rng, customers):
    """One row per profile change, each holding the whole profile after the change."""
    real, tie_keys = [], set()  # real: [customer_id, ts, email, city, newsletter, source]

    def change(state, country, first, last, attr=None):
        attr = attr or rng.choices(["email", "city", "newsletter"], weights=[25, 35, 40])[0]
        if attr == "newsletter":
            state["newsletter"] = "no" if state["newsletter"] == "yes" else "yes"
        elif attr == "city":
            state["city"] = rng.choice([c for c in CITIES[country] if c != state["city"]])
        else:
            old = state["email"]
            while state["email"] == old:
                state["email"] = "%s%s%d@example.%s" % (first[0], last, rng.randint(1, 99), rng.choice(["org", "net"]))

    people = {}
    for cid, signup, country in customers:
        first, last = rng.choice(FIRST), rng.choice(LAST)
        state = {"email": "%s.%s%d@example.com" % (first, last, rng.randint(1, 99)), "city": rng.choice(CITIES[country]),
                 "newsletter": rng.choice(["yes", "yes", "no"])}
        t0 = dt.datetime.combine(signup, dt.time(rng.randint(7, 22), rng.randint(0, 59), rng.randint(0, 59)))
        real.append([cid, t0, state["email"], state["city"], state["newsletter"], "signup"])
        n = rng.choices(range(7), weights=[22, 26, 22, 14, 9, 5, 2])[0]
        span = int((END_TS - t0).total_seconds())
        last_ts = t0
        for s in sorted(rng.sample(range(3600, span), n)):
            change(state, country, first, last)
            last_ts = t0 + dt.timedelta(seconds=s)
            real.append([cid, last_ts, state["email"], state["city"], state["newsletter"],
                         rng.choices(["web", "app", "support"], weights=[50, 35, 15])[0]])
        people[cid] = (state, country, first, last, last_ts)

    # Plant: 7 customers change two different things from two devices in the same second. Both rows start from the
    # same profile, so they disagree, and they are the customer's most recent records.
    room = sorted(c for c, p in people.items() if p[4] < END_TS - dt.timedelta(days=5))
    for cid in rng.sample(room, 7):
        state, country, first, last, last_ts = people[cid]
        gap = int((END_TS - last_ts).total_seconds())
        ts = last_ts + dt.timedelta(seconds=rng.randint(86400, min(gap, 20 * 86400)))
        for attr, source in zip(rng.sample(["email", "city", "newsletter"], 2), rng.sample(["web", "app"], 2)):
            s = dict(state)
            change(s, country, first, last, attr)
            real.append([cid, ts, s["email"], s["city"], s["newsletter"], source])
        tie_keys.add((cid, ts))

    rng.shuffle(real)
    real.sort(key=lambda r: r[1])  # update_id rises with updated_at; the order within a tied pair is arbitrary
    rows = []
    for i, (cid, ts, email, city, news, source) in enumerate(real):
        loaded = ts.replace(minute=0, second=0) + dt.timedelta(hours=1, minutes=5)  # the run after the hour ends
        rows.append([700001 + i, cid, ts, email, city, news, source, loaded])

    # Plant: double loads. Keep them off the first rows (the screen previews those) and off the tied pairs.
    pool = [r for r in rows[15:] if (r[1], r[2]) not in tie_keys]
    picked = rng.sample(pool, round(len(rows) * 0.07))
    n_exact = round(len(rows) * 0.04)
    exact = [list(r) for r in picked[:n_exact]]
    again = [r[:7] + [r[7] + dt.timedelta(hours=1)] for r in picked[n_exact:]]
    table = sorted(rows + exact + again, key=lambda r: (r[7], r[0]))
    return table, len(rows), len(exact), len(again)


def generate(seed: int = SEED):
    """Return a dict with the five tables' rows and the counts of what was planted."""
    rng = random.Random(seed)
    signups = sorted(OPEN + dt.timedelta(days=rng.randint(0, (LAST_SIGNUP - OPEN).days)) for _ in range(N_CUSTOMERS))
    customers = [(3001 + i, d, rng.choice(COUNTRY_PICK)) for i, d in enumerate(signups)]

    listed = [(name, cat, price) for cat, plist in CATALOG.items() for name, price in plist]
    rng.shuffle(listed)
    listed += [(name, None, price) for name, price in UNCATEGORIZED]  # added to the catalog last, not yet filed
    products = [(101 + i, name, cat, float(price)) for i, (name, cat, price) in enumerate(listed)]
    pids = [p[0] for p in products]
    weights = [rng.uniform(0.5, 2.0) for _ in products]
    price = {p[0]: p[3] for p in products}

    orders, addon = _build_orders(rng, customers)
    items = _build_items(rng, orders, addon, pids, weights)
    tie_cat = _plant_tie(rng, items, products)
    profiles, n_real, n_exact, n_again = _build_profiles(rng, customers)
    return {
        "customers": [(c, d.isoformat(), k) for c, d, k in customers],
        "orders": [(o, c, d.isoformat()) for o, c, d in orders],
        "order_items": [(o, p, q, price[p]) for o, p, q in items],
        "products": [(p, n, c) for p, n, c, _ in products],
        "profile_updates": [(u, c, _fmt(ts), e, city, n, s, _fmt(ld)) for u, c, ts, e, city, n, s, ld in profiles],
        "addons": len(addon), "tie_category": tie_cat, "real_updates": n_real, "loaded_twice": n_exact, "loaded_again": n_again,
    }


def build(out_dir: Path) -> str:
    """Write data.db into out_dir and return a one-line summary."""
    g = generate()
    write_database(out_dir / "data.db", [
        ("customers", [("customer_id", "INTEGER"), ("signup_date", "TEXT"), ("country", "TEXT")], g["customers"]),
        ("orders", [("order_id", "INTEGER"), ("customer_id", "INTEGER"), ("order_date", "TEXT")], g["orders"]),
        ("order_items", [("order_id", "INTEGER"), ("product_id", "INTEGER"), ("quantity", "INTEGER"), ("unit_price", "REAL")], g["order_items"]),
        ("products", [("product_id", "INTEGER"), ("product_name", "TEXT"), ("category", "TEXT")], g["products"]),
        ("profile_updates", [("update_id", "INTEGER"), ("customer_id", "INTEGER"), ("updated_at", "TEXT"), ("email", "TEXT"), ("city", "TEXT"),
                             ("newsletter", "TEXT"), ("source", "TEXT"), ("loaded_at", "TEXT")], g["profile_updates"]),
    ])
    return ("%d customers, %d orders (%d same-day add-ons), %d order lines, %d products (tie for 3rd planted in %s), "
            "%d profile rows (%d real updates, %d loaded twice, %d loaded again an hour later)"
            % (len(g["customers"]), len(g["orders"]), g["addons"], len(g["order_items"]), len(g["products"]), g["tie_category"],
               len(g["profile_updates"]), g["real_updates"], g["loaded_twice"], g["loaded_again"]))
