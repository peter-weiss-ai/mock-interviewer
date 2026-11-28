# Score: Dedup and latest record

Attempt `20440125-094500` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 88% | Approach 38 of 45: "Duplicate = the same update loaded more than once, so the same update_id", and why the whole row is the wrong test: "some copies have a different loaded_at (loaded again in a later run), so a DISTINCT on the whole row wouldn't catch those". Keeps `MIN(loaded_at)` but never says why the earliest copy; never says that same customer and same second is not a duplicate test. Logic 30 of 30: `GROUP BY` the seven other columns with `MIN(loaded_at)`, all columns kept, 1,073 rows (09:52:30). Check 20 of 25: "1,148 rows to start and 1,073 distinct update_ids. The query returns 1,073 rows", run and read (09:47:20, 09:52:30), and the copies inspected (09:49:10). The assumption "Copies of the same update_id are the same except for loaded_at" was not checked directly, though the 1,073 from a group-by that includes every other column implies it. |
| `dedup/p2` Current profile | 37.5% | 77% | Approach 32 of 45: `ROW_NUMBER` per customer, newest first, "keeps all the columns of that row"; "Most recent = updated_at ... (loaded_at is just when the job ran)"; "The duplicates from part 1 don't matter because only one row per customer is kept". Ties are raised, but the rule chosen, "loaded_at DESC takes the one that was loaded last", cannot break them: both rows of each of the 7 tied pairs share one `loaded_at` (checked by the grader: 7 customers, 2 update_ids, 1 load time each). No word on why not `MAX` plus a join. Logic 22 of 30: one row per customer, the latest, 380 rows (09:59:50), but for customers 3076, 3159, 3233, 3283, 3307, 3320 and 3376 which tied row comes back is still up to the database. Check 23 of 25: `COUNT(DISTINCT customer_id)` = 380 run (09:58:40) and matched; customer 3001 traced by hand (09:57:30) to "the 09-08 row (Phoenix, yes)". |
| `dedup/f1` Follow-up | 25% | 60% | Q1 (about 35%): "It keeps the one that was loaded last, because loaded_at DESC is my second sort key." A rule with a reason, but wrong about its own query on this data, since the tied rows came in the same load; it doesn't notice the two rows disagree, and offers no stable key such as `update_id` and no check of the tied rows. Q2 (about 85%): "No. Some updates were loaded again in a later run, so their loaded_at is different and DISTINCT * keeps both copies", and how to find out: "compare the row count after SELECT DISTINCT * with COUNT(DISTINCT update_id) ... GROUP BY update_id HAVING COUNT(*) > 1". It never ran `DISTINCT *`, so it gives no count for it, and it doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 88 + 0.375 × 77 + 0.25 × 60 = 33 + 28.875 + 15 = 76.9%, which rounds to 8/10. That is in the
7–8 band (both parts right, one real gap: the tie, which is left to chance, and the follow-up says it is resolved
when it isn't). The evidence fits the band, so the score stays at 8.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied, part 1 says "the same update_id".
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": not applied, the query
  returns 380 rows and the candidate checked 380 against `COUNT(DISTINCT customer_id)`.
- SCORING.md main-trap cap: not applied. `DISTINCT *` was avoided with the reason, and part 2 never returned 423 or
  387 rows.
- The fallback-recipe cap: not applied, the session has no recipe part.

Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Part 2 and follow-up 1, the tie-breaker.** `loaded_at DESC` can't separate the 7 tied pairs because both rows
   of each pair were written by the same load. The follow-up then states that the query "keeps the one that was
   loaded last", which is not what happens. The tied rows also disagree, which goes unmentioned.
2. **Part 1, the surviving copy.** It keeps `MIN(loaded_at)` without saying why, and never says that two real
   changes can share a customer and a second.
3. **Follow-up 2, no number.** It describes the right check but never ran `DISTINCT *` to show the gap.

The candidate's own note ("put rn in the WHERE on the first try and got an error", "GROUP BY with every column is
clunky", "Follow-up 2 felt rushed") misses the biggest gap, the tie-breaker. The first two points are syntax and
style, not scoring problems: the `WHERE rn = 1` error is outside the score, and the `GROUP BY` is a correct answer.
Follow-up 2 was in fact one of the stronger answers.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows | nothing: every run worked the first time |
| `dedup/p2` | 4 | ran, 380 rows | `misuse of aliased window function rn` at 09:56:15, from filtering the window result in the same `SELECT`. Fixed with a `WITH` step at 09:59:50 |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the outer filter ran after one error.

## Time

19:30 of 21:00. Part 1 took about 8.5 minutes, part 2 about 7.5, and the follow-up about 3.5.
