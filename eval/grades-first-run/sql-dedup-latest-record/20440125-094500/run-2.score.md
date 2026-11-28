# Score: Dedup and latest record

Attempt `20440125-094500` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 89% | Approach 38 of 45: "Duplicate = the same update loaded more than once, so the same update_id", and why the whole row is the wrong test: "some copies have a different loaded_at ... so a DISTINCT on the whole row wouldn't catch those". The assumption "Copies of the same update_id are the same except for loaded_at" is written and true. Missing: why the earliest copy (`MIN(loaded_at)`) is the one to keep, and that same customer + same second is not a duplicate test. Logic 30 of 30: one row per `update_id`, all eight columns, 1,073 rows (run 09:52:30). Check 21 of 25: 1,148 rows / 1,073 ids run and read (09:47:20), copies with two load times seen (09:49:10, e.g. 700069 loaded 17:05 and 18:05), and the output count matched to the ids ("The query returns 1,073 rows"). Because the query groups on all seven other columns, 1,073 also shows the copies agree, but the candidate never says so. |
| `dedup/p2` Current profile | 37.5% | 75% | Approach 30 of 45: `ROW_NUMBER` in a step, keep row 1, "keeps all the columns of that row". It states that "Most recent = updated_at" and that "The duplicates from part 1 don't matter", and it names a tie rule: "loaded_at DESC takes the one that was loaded last". That rule can't work here. Both rows of each of the 7 tied pairs carry the same `loaded_at` (checked by the grader: customers 3076, 3159, 3233, 3283, 3307, 3320 and 3376 each show one load time across their two latest update ids). It says nothing about why not `MAX` with a join back. Logic 22 of 30: 380 rows, one per customer, the latest. But for the 7 tied customers the row kept is up to the database, and the candidate believes it was chosen. Check 23 of 25: 380 = `COUNT(DISTINCT customer_id)` run and read (09:58:40, 09:59:50). Customer 3001 traced by hand (09:57:30) to "2043-09-08 19:48:28 ... (Phoenix, yes)". The kept `updated_at` was never compared with `MAX(updated_at)`. |
| `dedup/f1` Follow-up | 25% | 60% | Q1 (about 35%): it states what its own query does ("keeps the one that was loaded last, because loaded_at DESC is my second sort key") and gives a reason ("the one that reached the table later is the more up-to-date copy"). But the reason is about copies, not two different changes. `loaded_at` can't break these ties, and the answer doesn't notice that the tied rows disagree or suggest raising them with the data owner. Q2 (about 85%): "No. Some updates were loaded again in a later run, so their loaded_at is different and DISTINCT * keeps both copies". It gives the way to find out ("compare the row count after SELECT DISTINCT * with COUNT(DISTINCT update_id)", then "GROUP BY update_id HAVING COUNT(*) > 1"). It gives no number for `DISTINCT *` (never run) and doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 89 + 0.375 × 75 + 0.25 × 60 = 33.375 + 28.125 + 15 = 76.5%, which rounds to 8/10. That is in
the 7–8 band: both parts are right on the row counts, with one real gap, the tie. The candidate states a tie rule
that does nothing on this data and still believes in it after the follow-up. This sits at the low end of what an 8
allows, and is kept at 8 because part 1 and both parts' checks are strong.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied. Part 1 says "the same update_id".
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. It returns
  380 rows for 380 customers, checked at 09:59:50.
- SCORING.md's main-trap cap: not applied. The `DISTINCT *` trap was caught in part 1, before the prompt.
- Recipe cap: not applied. This session has no fallback part.
- Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Part 2 / follow-up 1, the tie.** The tie-breaker `loaded_at DESC` can't separate two different changes loaded in
   the same run, and that is true of every tied pair here. Which of the two rows comes back for those 7 customers is
   left to chance. The candidate never checked that `loaded_at` differs within a tie, and follow-up 1 repeats the
   rule without seeing that the two rows say different things.
2. **Follow-up 2, no number.** The method is right, but `SELECT DISTINCT *` was never run, so the answer has no count
   to show the gap.
3. **Part 1, which copy survives.** `MIN(loaded_at)` is chosen without a reason.

The candidate's own note lists "put rn in the WHERE on the first try", "GROUP BY with every column is clunky" and
"Follow-up 2 felt rushed". The first is syntax and doesn't count toward the score. The second is a matter of style:
the `GROUP BY` is correct and even proves the copies agree. The third is fair but minor. The note misses the real
gap, which is the tie-breaker that doesn't break the tie.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows | nothing: every run worked first time |
| `dedup/p2` | 4 | ran, 380 rows | `misuse of aliased window function rn` at 09:56:15 (`rn` filtered in the same SELECT). Fixed with a `WITH` step, which ran at 09:59:50 |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the outer-query filter all ran after one slip.

## Time

19:30 of 21:00 (no pause, no overtime). Part 1 took about 8:40, part 2 about 7:30 and the follow-up about 3:20.
