# Answer key: Dedup and latest record

Session `sql-dedup-latest-record` · 21 minutes · 1 question, 3 parts · data: `data/kitchen-store/`, table
`profile_updates`.

> This file holds the answers. Don't read it before taking the session.

Every query below was run on the data that `build_data.py` builds, and the block after it is its real output.
`tests/test_reference_answers.py` runs them again on every test run.

## How to score it

Use [rubric/SCORING.md](../rubric/SCORING.md) with these weights and caps.

Each part has a Points table: score each point as full, half or none and add them up; where the anchors and the points disagree, the anchors decide the band (SCORING.md step 2, item 3).

| Part | Weight |
|---|---|
| `dedup/p1` Remove the duplicates (SQL) | 37.5% |
| `dedup/p2` Current profile (SQL) | 37.5% |
| `dedup/f1` Follow-up, two questions (spoken) | 25% |

- **Capped at 5** if the candidate never says what makes two rows duplicates.
- **Capped at 5** if part 2 returns more than one row for some customers and the candidate doesn't notice.

## The data and what is planted

`profile_updates` holds one row per profile change, written as a full copy of the profile. The hourly load job
sometimes writes the same change twice. Rows per `update_id`, and how many different load times those copies carry:

```sql
SELECT copies, load_times, COUNT(*) AS updates,
       SUM(copies - 1) AS extra_rows
FROM (
  SELECT update_id, COUNT(*) AS copies,
         COUNT(DISTINCT loaded_at) AS load_times
  FROM profile_updates
  GROUP BY update_id
)
GROUP BY copies, load_times
ORDER BY copies, load_times;
```

```result
copies | load_times | updates | extra_rows
1 | 1 | 998 | 0
2 | 1 | 43 | 43
2 | 2 | 32 | 32
```

So there are 1,073 real updates in 1,148 rows. The 75 extra rows come in two kinds:

| Planted | Rows | Where it bites |
|---|---|---|
| Loaded twice by the same run: identical in every column | 43 extra | Part 1, the easy duplicates |
| Loaded again an hour later: identical except `loaded_at` | 32 extra | Part 1: `SELECT DISTINCT *` keeps them |
| Two different changes for the same customer in the same second, and they disagree | 7 customers | Part 2: the tie |

Two facts a careful candidate checks before leaning on `update_id`. Copies of one `update_id` never disagree on
anything except `loaded_at`, and `update_id` rises with `updated_at`, so it can break a tie in time order:

```sql
WITH versions AS (
  SELECT DISTINCT update_id, customer_id, updated_at, email,
         city, newsletter, source
  FROM profile_updates
), ordered AS (
  SELECT update_id, updated_at,
         LAG(updated_at) OVER (ORDER BY update_id) AS prev_at
  FROM (SELECT DISTINCT update_id, updated_at
        FROM profile_updates)
)
SELECT
  (SELECT COUNT(*) FROM versions) AS update_versions,
  (SELECT COUNT(DISTINCT update_id) FROM versions) AS update_ids,
  (SELECT COUNT(*) FROM ordered
   WHERE updated_at < prev_at) AS ids_out_of_time_order;
```

```result
update_versions | update_ids | ids_out_of_time_order
1073 | 1073 | 0
```

## Part 1: remove the duplicates (37.5%)

**Reference answer.** A duplicate is the same change loaded more than once, so the key is `update_id`, not the whole
row. Keep one copy per `update_id`: the earliest load is the tidy choice, and since the copies agree on everything
else, any copy gives the same profile.

```sql
WITH numbered AS (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY update_id
                            ORDER BY loaded_at) AS rn
  FROM profile_updates
)
SELECT update_id, customer_id, updated_at, email, city,
       newsletter, source, loaded_at
FROM numbered
WHERE rn = 1
ORDER BY update_id;
```

```result
update_id | customer_id | updated_at | email | city | newsletter | source | loaded_at
700001 | 3001 | 2043-01-05 13:34:41 | will.ueda84@example.com | Phoenix | yes | signup | 2043-01-05 14:05:00
700002 | 3002 | 2043-01-06 13:54:11 | dev.ortiz10@example.com | Vancouver | no | signup | 2043-01-06 14:05:00
700003 | 3003 | 2043-01-06 19:17:11 | olive.castro14@example.com | Toronto | yes | signup | 2043-01-06 20:05:00
(1073 rows)
```

Also right, at 1,073 rows each: `GROUP BY` the seven other columns with `MIN(loaded_at)`, or `SELECT DISTINCT` on
the seven columns without `loaded_at` (the prompt asks for all columns, so the candidate should say that one is
dropped). `SELECT * ... GROUP BY update_id` also returns 1,073 rows, but only because SQLite fills the other columns
from some row of the group; most engines reject it. The intent is right: note it under "how far from running".

**What earns credit.**

- *Approach and assumptions (45%).* Says what makes two rows duplicates (the same `update_id`) and why the whole row
  is the wrong test (`loaded_at` describes the load, not the change). Says which copy survives and why. Says that
  "same customer and same timestamp" is not a duplicate test, because two real changes can share a second.
- *Logic (30%).* One row per `update_id`, all columns kept.
- *Check (25%).* Rows left equal `COUNT(DISTINCT update_id)`, 1,073. No `update_id` appears twice in the output. The
  copies of an id agree with each other (the versions query above). 75 rows dropped is plausible for a job that
  "sometimes" double-loads.

**Points.**

| Share | Point | Points | Full / half / none |
|---|---|---|---|
| Approach and assumptions, 45 | A duplicate is the same `update_id` | 15 | Full: says so, or that every column but `loaded_at` matches. Half: "the same change", no column named. None: not said. |
| | The whole row is the wrong test: `loaded_at` describes the load, not the change | 14 | Full: says the copies can differ in `loaded_at` (follow-up 2 counts; note that it took the prompt). Half: "ignore `loaded_at`", no reason. None: the whole row is the test. |
| | Same customer and same second is not a duplicate | 8 | Full: says so, because two real changes can share a second. Half: raises it, no reason. None: not said, or it is the key used. |
| | Which copy survives, and why | 8 | Full: names it (the earliest load, or any, since the copies agree) and says why. Half: names it, no reason. None: not said. |
| Logic, 30 | One row per `update_id`, 1,073 rows | 24 | Full: as meant, 1,073 rows. Half: `DISTINCT *` corrected only in follow-up 2. None: 1,105, 1,066, 380 or 1,148 rows, left as they are. |
| | All columns kept | 6 | Full: all eight, or seven with the dropped `loaded_at` said. Half: `loaded_at` dropped without a word. None: other columns missing. |
| Check, 25 | Rows left equal `COUNT(DISTINCT update_id)`, 1,073 | 12 | Full: run and read. Half: named only, or run and not read. None: not there. |
| | The copies of an id agree with each other | 6 | Full: run and read. Half: named only, or run and not read. None: not there. |
| | No `update_id` appears twice in the output | 4 | Full: run and read. Half: named only, or run and not read. None: not there. |
| | 75 rows dropped is plausible for a job that "sometimes" double-loads | 3 | Full: the number dropped and whether it fits. Half: the number alone. None: not there. |

**Wrong answers, and the mistake behind each number.**

| Rows returned | What happened |
|---|---|
| 1,105 | `SELECT DISTINCT *`. It removes the 43 rows that match in every column and keeps the 32 that were loaded again an hour later, because their `loaded_at` differs. The main trap of this part. |
| 1,066 | Deduplicated on `customer_id` and `updated_at`. That throws away 7 real updates: two different changes made in the same second. |
| 380 | One row per customer. That is part 2's question. |
| 1,148 | Nothing removed. |

```sql
SELECT
  (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM profile_updates))
    AS distinct_star,
  (SELECT COUNT(*) FROM (SELECT DISTINCT customer_id, updated_at
                         FROM profile_updates))
    AS customer_and_time,
  (SELECT COUNT(DISTINCT customer_id) FROM profile_updates)
    AS one_per_customer,
  (SELECT COUNT(*) FROM profile_updates) AS nothing_removed,
  (SELECT COUNT(DISTINCT update_id) FROM profile_updates)
    AS right_answer;
```

```result
distinct_star | customer_and_time | one_per_customer | nothing_removed | right_answer
1105 | 1066 | 380 | 1148 | 1073
```

## Part 2: each customer's most recent record (37.5%)

**Reference answer.** One row per customer, 380 in all (every customer has at least one row). "Most recent" means
the largest `updated_at`, not the latest `loaded_at`. `ROW_NUMBER` keeps exactly one row per customer, and the
second sort key decides the tie.

```sql
WITH ranked AS (
  SELECT *,
         ROW_NUMBER() OVER (
           PARTITION BY customer_id
           ORDER BY updated_at DESC, update_id DESC) AS rn
  FROM profile_updates
)
SELECT customer_id, updated_at, email, city, newsletter
FROM ranked
WHERE rn = 1
ORDER BY customer_id;
```

```result
customer_id | updated_at | email | city | newsletter
3001 | 2043-09-08 19:48:28 | will.ueda84@example.com | Phoenix | yes
3002 | 2043-08-19 01:11:01 | dev.ortiz10@example.com | Vancouver | yes
3003 | 2043-01-06 19:17:11 | olive.castro14@example.com | Toronto | yes
3004 | 2043-06-05 04:49:15 | dev.adler2@example.com | Perth | yes
3005 | 2043-02-09 19:56:13 | kira.hale2@example.com | Calgary | yes
(380 rows)
```

The duplicates from part 1 don't change this result, because `ROW_NUMBER` keeps one row and the copies agree on
every column returned. The ties do. For 7 customers the two latest updates share an `updated_at` and say different
things:

```sql
WITH latest AS (
  SELECT customer_id, MAX(updated_at) AS updated_at
  FROM profile_updates
  GROUP BY customer_id
), at_latest AS (
  SELECT DISTINCT p.update_id, p.customer_id, p.updated_at,
         p.email, p.city, p.newsletter, p.source
  FROM profile_updates p
  JOIN latest l ON l.customer_id = p.customer_id
               AND l.updated_at = p.updated_at
)
SELECT *
FROM at_latest
WHERE customer_id IN (SELECT customer_id FROM at_latest
                      GROUP BY customer_id
                      HAVING COUNT(*) > 1)
ORDER BY customer_id, update_id;
```

```result
update_id | customer_id | updated_at | email | city | newsletter | source
700101 | 3076 | 2043-03-06 15:46:22 | gvance5@example.net | Calgary | no | web
700102 | 3076 | 2043-03-06 15:46:22 | grace.vance53@example.com | Toronto | no | app
700273 | 3159 | 2043-05-16 18:50:42 | finn.hale2@example.com | Toronto | yes | app
700274 | 3159 | 2043-05-16 18:50:42 | fhale2@example.net | Toronto | no | web
700926 | 3233 | 2043-10-13 20:18:47 | pprice56@example.org | Phoenix | yes | app
700927 | 3233 | 2043-10-13 20:18:47 | pprice56@example.org | Boston | no | web
700932 | 3283 | 2043-10-14 12:09:44 | uklein12@example.net | Boston | yes | app
700933 | 3283 | 2043-10-14 12:09:44 | uklein64@example.net | Austin | yes | web
700694 | 3307 | 2043-09-06 00:55:28 | tito99@example.net | London | no | app
700695 | 3307 | 2043-09-06 00:55:28 | tessa.ito97@example.com | Bristol | no | web
700732 | 3320 | 2043-09-14 20:30:03 | maya.quist44@example.com | Vancouver | yes | app
700733 | 3320 | 2043-09-14 20:30:03 | maya.quist44@example.com | Toronto | no | web
700984 | 3376 | 2043-10-20 00:26:06 | will.fischer44@example.com | Atlanta | no | web
700985 | 3376 | 2043-10-20 00:26:06 | will.fischer44@example.com | Chicago | yes | app
```

Both rows of each pair were loaded by the same run, so `loaded_at` can't break the tie. The reference keeps the
higher `update_id` (Toronto for customer 3076). Keeping the lower one is just as right. What counts is that the rule
is stated, has a reason, and gives the same answer on every run.

**What earns credit.**

- *Approach and assumptions (45%).* `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, <tie
  breaker>)` in a step, then keep row 1, and why: `GROUP BY` with `MAX(updated_at)` finds the time but loses the rest
  of the row, and joining back for it returns two rows whenever the latest time appears twice. States that "most
  recent" is `updated_at`, that duplicates are harmless here (or builds on part 1), and what happens on a tie.
- *Logic (30%).* Exactly one row per customer, the latest one, with a tie broken on purpose.
- *Check (25%).* `COUNT(*)` equals `COUNT(DISTINCT customer_id)`, 380. The kept `updated_at` equals each customer's
  `MAX(updated_at)`. One customer with several changes traced by hand: 3001's latest is 2043-09-08 19:48:28, not the
  signup row of 2043-01-05.
- Knowing that `QUALIFY` exists is enough. On this screen it is a syntax error; the intent is right.

**Points.**

| Share | Point | Points | Full / half / none |
|---|---|---|---|
| Approach and assumptions, 45 | `ROW_NUMBER` per customer, newest first, keep row 1, and why not a `MAX` join | 14 | Full: the construct and why: the `MAX` join loses the row, or returns two on a tied time. Half: the construct, no reason. None: not said, or the `MAX` join chosen. |
| | "Most recent" is `updated_at` | 8 | Full: says so, not `loaded_at`. Half: "the latest time", no column named. None: not said, or `loaded_at`. |
| | Part 1's copies are harmless here, or part 2 builds on part 1 | 8 | Full: says either, with the reason (one row kept, the copies agree). Half: mentions the copies, not how they're handled. None: not said. |
| | What happens on a tie | 15 | Full: a tied `updated_at` named and a rule with a reason (follow-up 1 counts; note that it took the prompt). Half: the tie named, no rule or no reason. None: not said. |
| Logic, 30 | Exactly one row per customer, 380 rows | 12 | Full: as meant, 380 rows. Half: extra rows (423, 401 or 387) noticed only in follow-up 1. None: extra rows never noticed. |
| | The latest record | 10 | Full: newest `updated_at` first. Half: the bare-column `MAX(updated_at) ... GROUP BY customer_id`, with no word that only SQLite fills the other columns from that row. None: `DESC` missing, so 3001 shows 2043-01-05 13:34:41. |
| | The tie broken on purpose | 8 | Full: a second sort key, or part 2 says the tie is left open. Half: left open, said only in follow-up 1. None: `updated_at DESC` alone, no word. |
| Check, 25 | `COUNT(*)` equals `COUNT(DISTINCT customer_id)`, 380 | 10 | Full: run and read. Half: named only, or run and not read. None: not there. |
| | The kept `updated_at` equals each customer's `MAX(updated_at)` | 8 | Full: run and read. Half: named only, or run and not read. None: not there. |
| | One customer with several changes traced by hand (3001: 2043-09-08 19:48:28) | 7 | Full: looked up and compared. Half: named only, or a customer with one row. None: not there. |

**Wrong answers, and the mistake behind each number.**

| Result | What happened |
|---|---|
| 423 rows for 380 customers | Joined back to `MAX(updated_at)` per customer, or `RANK() = 1`. Every duplicated copy of a latest record and both rows of each tie come back. The classic miss. |
| 401 rows | `SELECT DISTINCT *` first, then the `MAX` join. The reloaded copies and the ties are still there. |
| 387 rows | Duplicates removed correctly, then the `MAX` join or `RANK() = 1`: the 7 extra rows are the ties. |
| 380 rows, each customer's first record | The window sorted ascending (`DESC` missing). Customer 3001 shows 2043-01-05 13:34:41. |
| 380 rows, right except possibly the 7 tied customers | `ROW_NUMBER` ordered by `updated_at DESC` alone. It looks right, but which tied row comes back is up to the database and can change between engines or runs. Full credit only if the candidate says the tie is unresolved. |
| 380 rows from `SELECT customer_id, MAX(updated_at), email, ... GROUP BY customer_id` | SQLite fills the other columns from the row that holds the maximum. Elsewhere this is an error. Ask whether the candidate knows that. |

```sql
WITH latest AS (
  SELECT customer_id, MAX(updated_at) AS m
  FROM profile_updates GROUP BY customer_id
), deduped AS (
  SELECT * FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY update_id
                                 ORDER BY loaded_at) AS rn
    FROM profile_updates)
  WHERE rn = 1
), distinct_rows AS (
  SELECT DISTINCT * FROM profile_updates
)
SELECT
  (SELECT COUNT(*) FROM profile_updates p JOIN latest l
     ON l.customer_id = p.customer_id AND l.m = p.updated_at)
    AS max_join,
  (SELECT COUNT(*) FROM (
     SELECT RANK() OVER (PARTITION BY customer_id
                         ORDER BY updated_at DESC) AS r
     FROM profile_updates) WHERE r = 1)
    AS rank_1,
  (SELECT COUNT(*) FROM distinct_rows p JOIN latest l
     ON l.customer_id = p.customer_id AND l.m = p.updated_at)
    AS distinct_then_join,
  (SELECT COUNT(*) FROM deduped p JOIN latest l
     ON l.customer_id = p.customer_id AND l.m = p.updated_at)
    AS dedup_then_join;
```

```result
max_join | rank_1 | distinct_then_join | dedup_then_join
423 | 423 | 401 | 387
```

Where the 43 extra rows of the `MAX` join come from:

```sql
WITH latest AS (
  SELECT customer_id, MAX(updated_at) AS m
  FROM profile_updates GROUP BY customer_id
), joined AS (
  SELECT p.* FROM profile_updates p
  JOIN latest l ON l.customer_id = p.customer_id
               AND l.m = p.updated_at
), per_customer AS (
  SELECT customer_id, COUNT(*) AS n,
         COUNT(DISTINCT update_id) AS ids,
         COUNT(DISTINCT loaded_at) AS loads
  FROM joined GROUP BY customer_id
)
SELECT CASE WHEN n = 1 THEN 'one row'
            WHEN ids > 1 THEN 'two updates, same time'
            WHEN loads = 1 THEN 'loaded twice in one run'
            ELSE 'loaded again an hour later' END AS why,
       COUNT(*) AS customers, SUM(n - 1) AS extra_rows
FROM per_customer
GROUP BY why
ORDER BY customers DESC;
```

```result
why | customers | extra_rows
one row | 337 | 0
loaded twice in one run | 22 | 22
loaded again an hour later | 14 | 14
two updates, same time | 7 | 7
```

## Follow-up: two questions, no code (25%)

**1. Two records share the latest `updated_at`: which one does the query keep, and which should it?**

- *Strong.* Says what the candidate's own query does: with `updated_at DESC` alone, `ROW_NUMBER` keeps one of the two
  at the database's whim; `RANK` or a `MAX` join keeps both. Chooses a rule and gives the reason: the higher
  `update_id`, on the stated assumption that ids are issued in the order changes arrive (true in this data, and
  worth confirming with whoever owns the source system), or a priority by `source` as a business rule to confirm.
  Says `loaded_at` can't help, because both rows of every tied pair came in the same load. Best of all, notices that
  the two rows disagree (each changed a different field from the same starting profile), so either choice loses a
  change, and suggests listing the 7 customers for the data owner.
- *Weak.* "It doesn't matter", or "pick either", with no rule.

**2. Is `SELECT DISTINCT *` enough for part 1?**

- *Strong.* No: it returns 1,105 rows where 1,073 is right, because the 32 updates loaded again an hour later differ
  in `loaded_at`. Shows how to find out: compare the row count after `DISTINCT` with `COUNT(DISTINCT update_id)`, or
  `GROUP BY update_id HAVING COUNT(*) > 1` on the result and look at which column differs. Also says when it would
  be enough: a double load inside one run, where every column matches.
- *Weak.* A bare yes, or "no, use ROW_NUMBER" without saying what `DISTINCT` misses.

If part 1 used `DISTINCT *` and the candidate corrects it here, credit most of part 1's trap and note that it took
the prompt.

**Points.**

| Question | Point | Points | Full / half / none |
|---|---|---|---|
| 1. The tie, 50 | What the candidate's own query keeps | 12 | Full: says it for their query (`updated_at DESC` alone: one at the database's whim; `RANK` or a `MAX` join: both). Half: a general answer, not their query. None: not said. |
| | A rule, and why | 20 | Full: one rule with its reason (the higher `update_id`, assuming ids follow arrival order; or a `source` priority to confirm). Half: a rule with no reason, or two and no choice. None: "it doesn't matter", "pick either". |
| | `loaded_at` can't break it | 8 | Full: says so, because both rows came in the same load. Half: says so, no reason. None: not said, or `loaded_at` offered as the tie-breaker. |
| | The two rows disagree, so either choice loses a change | 10 | Full: says so and suggests listing the 7 customers for the data owner. Half: one of the two. None: neither. |
| 2. `DISTINCT *`, 50 | No, and what it misses | 18 | Full: no, because the copies loaded again an hour later differ in `loaded_at`. Half: "no, use `ROW_NUMBER`", nothing on what it misses. None: yes. |
| | The numbers | 10 | Full: 1,105 rows where 1,073 is right, or the 32 left over. Half: one number. None: no number. |
| | How to find out | 14 | Full: a concrete test: the count after `DISTINCT` against `COUNT(DISTINCT update_id)`, or `GROUP BY update_id HAVING COUNT(*) > 1` and which column differs. Half: "compare the counts", nothing named to compare. None: not said. |
| | When it would be enough | 8 | Full: a double load inside one run, where every column matches. Half: "it catches exact copies", no case named. None: not said. |

## Anchors

| Score | What it looks like here |
|---|---|
| 9–10 | Duplicates defined by `update_id` with the reason, 1,073 rows; one row per customer with a stated tie-breaker, 380 rows; checks run and read; both follow-ups answered with the numbers. |
| 7–8 | Both parts right, but one gap: the tie left to chance until the follow-up, or a part with no real check. |
| 5–6 | One main trap missed: `DISTINCT *` left in part 1, or 423 or 387 rows in part 2, noticed only in the follow-up. |
| 3–4 | Both traps missed, or part 2 never gets to one row per customer. |
| 1–2 | No working idea of either part. |

## How far from running

Note, outside the score: whether `WITH ... AS (...)`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and
filtering on the window result in an outer query ran, and after how many tries. The errors this screen gives for the
usual slips:

| Error | Cause |
|---|---|
| `misuse of aliased window function rn` | The window result filtered in the `WHERE` of the same `SELECT` (or of the same step). |
| `misuse of window function ROW_NUMBER()` | The window function written out inside `WHERE`. |
| `near "ROW_NUMBER": syntax error` | `QUALIFY`, which SQLite doesn't have: it reads the word as a table alias. |
