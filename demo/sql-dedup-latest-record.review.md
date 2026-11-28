# Dedup and latest record

A sample review of a made-up candidate's attempt, written the way a review of your own attempt would be. **7/10** in
20:40 of 21 minutes. Both queries ended up right and every query ran. The gap is the tie in part 2: for 7 customers
the latest record is picked by chance, and that only came out when the follow-up asked. The score file beside this
review shows the arithmetic.

## Part 1 · Remove the duplicates
**The question:** Return `profile_updates`, all columns, with every real update in it exactly once.
**Solution**
Key on `update_id`, the change, not on the whole row: `loaded_at` describes the load, so two copies of one change can
differ in it. Keep the earliest load of each.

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

**Why it's right**
The table holds 1,073 real updates in 1,148 rows. 43 of them were loaded twice by the same run and match in every
column; 32 were loaded again an hour later and differ only in `loaded_at`. `SELECT DISTINCT *` removes the first kind
and keeps the second, which is why it returns 1,105. The copies of an `update_id` never disagree on anything but
`loaded_at`, so keeping the earliest load loses nothing. This query shows both facts:

```sql
SELECT copies, load_times, COUNT(*) AS updates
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
copies | load_times | updates
1 | 1 | 998
2 | 1 | 43
2 | 2 | 32
```

**What you did:** right, 1,073 rows, after a count caught `SELECT DISTINCT *` at 1,105.
- The definition of a duplicate was the right one, and so was the reason for a window function.
- The written assumption was not: "the copies of a change are identical" is false for 32 updates. The query is right
  only because it keys on `update_id`. The copies query above, run before writing the assumption, would have shown it.
- Say why you keep the copy you keep. "Keep the first one" is fine; "the earliest load, and the copies agree on
  everything else" is the sentence that earns the credit.

## Part 2 · Current profile
**The question:** One row per customer with their most recent profile record: the customer, when it was updated, and
the email, city and newsletter setting on it.
**Solution**
`ROW_NUMBER` keeps exactly one row per customer. The second sort key decides the tie, on purpose.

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
(380 rows)
```

**Why it's right**
`MAX(updated_at)` joined back returns 423 rows: every duplicated copy of a latest record comes back, and so do both
rows of each tie. `ROW_NUMBER` removes both problems at once, but only the second sort key decides which of two
records with the same time survives. These are the 7 customers where that matters. Both rows of each pair came in
the same load, so `loaded_at` can't break the tie; `update_id` can, because it rises with `updated_at` in this data.

```sql
WITH latest AS (
  SELECT customer_id, MAX(updated_at) AS updated_at
  FROM profile_updates
  GROUP BY customer_id
)
SELECT p.customer_id, p.update_id, p.city, p.loaded_at
FROM (SELECT DISTINCT update_id, customer_id, updated_at,
             city, loaded_at
      FROM profile_updates) p
JOIN latest l ON l.customer_id = p.customer_id
             AND l.updated_at = p.updated_at
WHERE p.customer_id IN (3076, 3159, 3233, 3283, 3307, 3320, 3376)
ORDER BY p.customer_id, p.update_id;
```

```result
customer_id | update_id | city | loaded_at
3076 | 700101 | Calgary | 2043-03-06 16:05:00
3076 | 700102 | Toronto | 2043-03-06 16:05:00
3159 | 700273 | Toronto | 2043-05-16 19:05:00
3159 | 700274 | Toronto | 2043-05-16 19:05:00
3233 | 700926 | Phoenix | 2043-10-13 21:05:00
3233 | 700927 | Boston | 2043-10-13 21:05:00
3283 | 700932 | Boston | 2043-10-14 13:05:00
3283 | 700933 | Austin | 2043-10-14 13:05:00
3307 | 700694 | London | 2043-09-06 01:05:00
3307 | 700695 | Bristol | 2043-09-06 01:05:00
3320 | 700732 | Vancouver | 2043-09-14 21:05:00
3320 | 700733 | Toronto | 2043-09-14 21:05:00
3376 | 700984 | Atlanta | 2043-10-20 01:05:00
3376 | 700985 | Chicago | 2043-10-20 01:05:00
```

**What you did:** 380 rows, but the 7 tied customers get whichever record the database happens to return.
- Catching the 423 rows with a count of customers was exactly the right check, and fast.
- The query orders by `updated_at DESC` alone, and neither the Approach nor the Assuming box mentions ties. A query
  that looks right and isn't fully defined is the trap of this part.
- One more check would have found it: compare each kept row with its customer's `MAX(updated_at)`, then look for
  customers where that time appears twice.

## Follow-up · Two questions
**The question:** (1) Two records for one customer share the latest `updated_at`: which does your query keep, and
which should it? (2) Is `SELECT DISTINCT *` enough for part 1?
**Solution**
1. With `updated_at DESC` alone, `ROW_NUMBER` keeps one of the two at the database's discretion, and it can change
   between runs or engines. Keep the higher `update_id`, assuming ids are issued in the order changes arrive (true
   here, and worth confirming with the table's owner). `loaded_at` can't help: both rows of every tied pair came in
   the same load. The two rows also disagree with each other, so either choice loses a change: list the 7 customers
   for whoever owns the data.
2. No: 1,105 rows where 1,073 is right, because the 32 updates loaded again an hour later differ in `loaded_at`.
   Compare the count after `DISTINCT` with `COUNT(DISTINCT update_id)`. `DISTINCT *` would be enough only for a double
   load inside one run, where every column matches.

**Why it's right**
Any rule that is stated, has a reason and gives the same answer every time is right for question 1. The tied records
are two different changes, not two copies, which is why picking one is a business decision as much as a SQL one.

**What you did:** question 2 strong; question 1 the right rule, with one wrong fallback.
- Question 2 used your own numbers from part 1 (1,105 and 1,073) and the right way to find out. Add when `DISTINCT *`
  is enough, and it is complete.
- Question 1: naming your own query's behavior and choosing `update_id DESC` with its assumption was the strong
  part. The fallback, "loaded_at would do: keep the one loaded last", doesn't work here: the query above shows both
  rows of each pair with the same `loaded_at`.

## What to remember
- A duplicate is defined by what the row describes (the change), not by every column matching.
- `ROW_NUMBER` needs a sort key that can't tie, or a stated rule for the tie. Ask "can two rows have the same value
  here?" every time you write `ORDER BY` inside `OVER`.
- Count the rows against the entities after every step: it caught the 423 here within two minutes.
- Check an assumption with a query before you write it down.
