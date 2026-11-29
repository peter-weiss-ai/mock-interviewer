# Score: Dedup and latest record

Attempt `20440125-094500` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 79.5% | Approach 33 of 45: "Duplicate = the same update loaded more than once, so the same update_id" (15/15); "some copies have a different loaded_at (loaded again in a later run), so a DISTINCT on the whole row wouldn't catch those", seen in the 09:49:10 run (14/14); never says that same customer and same second is not a duplicate (0/8); "take MIN(loaded_at)" names the surviving copy, but gives no reason for the earliest (4/8). Logic 30 of 30: `GROUP BY` the seven other columns with `MIN(loaded_at)`, all eight columns, 1,073 rows (09:52:30). Check 16.5 of 25: "1,148 rows to start and 1,073 distinct update_ids. The query returns 1,073 rows", run and read at 09:47:20 and 09:52:30 (12/12); that the copies agree is written as an assumption ("Copies of the same update_id are the same except for loaded_at") and not checked on its own (3/6); no check that no `update_id` appears twice (0/4); the start and end counts are given, but the number dropped and whether it fits are not (1.5/3). |
| `dedup/p2` Current profile | 37.5% | 80.5% | Approach 37.5 of 45: "ROW_NUMBER per customer, newest updated_at first, keep row 1 ... keeps all the columns of that row" (14/14); "Most recent = updated_at ... (loaded_at is just when the job ran)" (8/8); "The duplicates from part 1 don't matter because only one row per customer is kept" (8/8); the tie is named with a rule and a reason ("loaded_at DESC takes the one that was loaded last"), but the rule can't work: both rows of each of the 7 tied pairs carry the same `loaded_at` (grader check, below), so half (7.5/15). Logic 26 of 30: 380 rows (12/12), newest first (10/10); the second sort key is there, but it leaves all 7 ties to the database (4/8). Check 17 of 25: "380 rows, and COUNT(DISTINCT customer_id) is 380", run 09:58:40 and 09:59:50 (10/10); kept `updated_at` never compared with `MAX(updated_at)` (0/8); customer 3001 traced by hand at 09:57:30, "returns the 09-08 row (Phoenix, yes)" (7/7). |
| `dedup/f1` Follow-up | 25% | 42% | Question 1, 10 of 50: "It keeps the one that was loaded last, because loaded_at DESC is my second sort key" is not what the query does on the tied pairs, which share a load time (0/12); the rule "the one that reached the table later is the more up-to-date copy" has a reason but can't break these ties (10/20); `loaded_at` is offered as the tie-breaker (0/8); doesn't notice that the tied rows disagree (0/10). Question 2, 32 of 50: "No. Some updates were loaded again in a later run, so their loaded_at is different and DISTINCT * keeps both copies" (18/18); no numbers in the answer, and 1,105 was never run (0/10); "compare the row count after SELECT DISTINCT * with COUNT(DISTINCT update_id) ... GROUP BY update_id HAVING COUNT(*) > 1" (14/14); doesn't say when `DISTINCT *` would be enough (0/8). |

**Arithmetic.** 0.375 × 79.5 + 0.375 × 80.5 + 0.25 × 42 = 29.81 + 30.19 + 10.5 = 70.5%, which rounds to 7/10. That is
in the 7–8 band, and the evidence fits it: both parts return the right row counts, and the one real gap is the tie,
where the chosen tie-breaker looks deliberate but doesn't separate the tied rows. Low in the band, because the
follow-up repeats that tie-breaker instead of catching it.

**Grader check** (run through `server.run_sql`, read-only): for each of the 7 customers whose latest `updated_at`
appears twice (3076, 3159, 3233, 3283, 3307, 3320, 3376), the two `update_id`s share one `loaded_at`
(`COUNT(DISTINCT loaded_at)` = 1 for all 7). The reference counts were also re-run: `DISTINCT *` 1,105,
`COUNT(DISTINCT update_id)` 1,073, all rows 1,148, customers 380, and the candidate's `GROUP BY` shape 1,073.

**Caps checked.**
- "Capped at 5 if the candidate never says what makes two rows duplicates": not applied. Part 1 says "the same update_id".
- "Capped at 5 if part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. Part 2 returns 380 rows for 380 customers, checked at 09:58:40 and 09:59:50.
- SCORING.md main-trap cap (5): not applied. The `DISTINCT *` trap was caught in part 1, and part 2 keeps one row per customer.
- SCORING.md cap for a visibly wrong result (5): not applied. No result has more rows than entities.
- Fallback-recipe cap (8): not applicable, because this session has no recipe part.
- Nothing in the attempt or runs log gave instructions to the grader.

## Weakest answers

1. **Part 2 and follow-up 1, the tie.** `loaded_at DESC` is offered as the tie-breaker, and follow-up 1 says it "keeps
   the one that was loaded last". Both rows of every tied pair came in the same load, so for the 7 customers the row
   kept is left to the database. The follow-up also misses that the tied rows disagree.
2. **Follow-up 2, the details.** The reasoning and the test are right, but there are no numbers (1,105 was never run)
   and no word on when `DISTINCT *` would be enough.
3. **Part 1, the assumptions.** It never says that same customer and same second is not a duplicate, and never says
   why the earliest load is the copy to keep.

The candidate's own note ("put rn in the WHERE on the first try", "GROUP BY with every column is clunky", "Follow-up 2
felt rushed") gets the third item partly right. The first two are syntax and style, and neither costs points: the
`rn` error was fixed within four minutes, and the `GROUP BY` shape is one of the right answers. The note misses the
biggest gap, the tie-breaker that doesn't separate the tied rows.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows | nothing: every run worked first time |
| `dedup/p2` | 4 | ran, 380 rows | `misuse of aliased window function rn` at 09:56:15 (the `ROW_NUMBER` result filtered in the `WHERE` of the same `SELECT`); fixed with a `WITH` step at 09:59:50 |

Close to running: `WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the filter in an outer query all
ran, after one slip.

## Time

19:30 of 21:00, no pauses. Part 1 took about 8:40, part 2 about 7:30, and the follow-up about 3:20.
