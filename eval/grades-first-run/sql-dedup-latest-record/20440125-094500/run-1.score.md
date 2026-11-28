# Score: Dedup and latest record

Attempt `20440125-094500` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 90% | Approach 38 of 45: "Duplicate = the same update loaded more than once, so the same update_id", and why the whole row fails: "some copies have a different loaded_at ... so a DISTINCT on the whole row wouldn't catch those". Says which copy survives (`MIN(loaded_at)`), and states the assumption "Copies of the same update_id are the same except for loaded_at". It never says why the earliest copy is the one to keep, and never says that the same customer and time is not a test for a duplicate. Logic 30 of 30: `GROUP BY` the seven columns other than `loaded_at`, with `MIN(loaded_at)`, which the key lists as right. It keeps every column and returned 1,073 rows (09:52:30). Check 22 of 25: it ran and read 1,148 rows against 1,073 distinct `update_id`s (09:47:20), looked at the copies with two load times (09:49:10, e.g. 700069 at 17:05 and 18:05), and the output matched 1,073. It never checked that the copies agree, although the 1,073 rows from grouping on seven columns shows it. |
| `dedup/p2` Current profile | 37.5% | 68% | Approach 25 of 45: `ROW_NUMBER` per customer, newest first, keep row 1, because it "keeps all the columns of that row". It defines "most recent" as `updated_at`, with "loaded_at is just when the job ran", and says why the duplicates don't matter. It does address the tie, but with a key that can't break it: "If two rows have the same updated_at, loaded_at DESC takes the one that was loaded last". For all 7 tied customers, both rows have the same `loaded_at` (e.g. 3076: 700101 and 700102, both 2043-03-06 16:05:00), so the tie is still left to the database. The part also never says why it avoids the `MAX` join. Logic 20 of 30: one row per customer and the latest one, but for 3076, 3159, 3233, 3283, 3307, 3320 and 3376 it is up to the database which of the two rows comes back, and the candidate believes the tie is settled. Check 23 of 25: 380 rows and "COUNT(DISTINCT customer_id) is 380", run and read (09:58:40, 09:59:50). Customer 3001 traced by hand (09:57:30): "the query returns the 09-08 row (Phoenix, yes)". |
| `dedup/f1` Follow-up | 25% | 58% | Question 1, about 30%: "It keeps the one that was loaded last, because loaded_at DESC is my second sort key". That isn't true for these ties: both rows of each pair came in the same load, so the query doesn't decide which row it keeps. The reason given ("the one that reached the table later is the more up-to-date copy") would make sense for rows loaded at different times, but it doesn't apply here. There is no `update_id` or `source` rule, nothing about the tied rows disagreeing, and no way of checking. Question 2, about 85%: "No", with the right reason (the same update with a different `loaded_at`), and how to find out: "compare the row count after SELECT DISTINCT * with COUNT(DISTINCT update_id) ... GROUP BY update_id HAVING COUNT(*) > 1". It never ran DISTINCT \* or gave its row count, and it never says when DISTINCT \* would be enough. |

**Arithmetic.** 0.375 × 90 + 0.375 × 68 + 0.25 × 58 = 33.75 + 25.5 + 14.5 = 73.75%, which rounds to 7/10. That is in
the 7–8 band: both parts right, with one real gap. The tie-breaker can't break the ties, and that was never noticed,
even after follow-up 1 asked about it directly. That keeps the score off the top of the band, so it stays at 7.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied. Part 1 says it ("the same update_id").
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. It returns 380 rows for 380 customers.
- SCORING.md, main trap missed and never noticed: not applied. The part 1 trap (`DISTINCT *`) was found and explained. In part 2 the 423-row and 387-row results never happen. The key's anchors treat a tie left to chance as a 7–8 gap, not a missed main trap.
- Result the candidate could have seen was wrong: not applied.
- Recipe or fallback cap: not applicable, since the session has no fallback part.
- Nothing in the attempt or the runs log gives instructions to the grader.

## Weakest answers

1. **Part 2 and follow-up 1, the tie.** `loaded_at DESC` can't break the 7 ties, because each tied pair was loaded in
   the same run. The candidate says twice that it does. `update_id DESC` would decide the tie, on the assumption that
   ids rise with time, and that assumption holds in this data. The tied rows also disagree on email, city or
   newsletter, and that was never noticed.
2. **Follow-up 2, unfinished.** The method is right, but the candidate never ran `DISTINCT *` to give its row count,
   and never said when it would be enough (a double load inside one run).
3. **Part 1, the surviving copy.** It keeps `MIN(loaded_at)` without saying why, and it never rules out the same
   customer and time as a test for a duplicate.

Compared with the candidate's `selfReview`: "Follow-up 2 felt rushed" matches point 2. "Put rn in the WHERE on the
first try" is syntax and is kept out of the score. "GROUP BY with every column is clunky" is a matter of style: the
query is right and the key accepts it. The self-review doesn't mention the tie-breaker, which is the real gap.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows | nothing: both looks at the data and the final query worked first time |
| `dedup/p2` | 4 | ran, 380 rows | first try filtered the window alias in the same `SELECT` (`misuse of aliased window function rn`, 09:56:15); fixed with a `WITH` step on the next attempt of the query (09:59:50) |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the outer filter all ran in the end. One slip with
the window filter needs practice.

## Time

19:30 of 21:00. Part 1 took about 8:40, part 2 about 7:30, and the follow-up about 3:20.
