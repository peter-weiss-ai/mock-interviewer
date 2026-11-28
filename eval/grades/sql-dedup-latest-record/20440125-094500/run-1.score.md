# Score: Dedup and latest record

Attempt `20440125-094500` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 88% | Approach 38 of 45: "Duplicate = the same update loaded more than once, so the same update_id", and why the whole row is the wrong test: "some copies have a different loaded_at (loaded again in a later run), so a DISTINCT on the whole row wouldn't catch those". It keeps `MIN(loaded_at)` without saying why the first load is the one to keep. It never says that the same customer and second is not a duplicate test. Logic 30 of 30: `GROUP BY` the seven other columns with `MIN(loaded_at)`, all columns kept, 1,073 rows (09:52:30). Check 20 of 25: "1,148 rows to start and 1,073 distinct update_ids. The query returns 1,073 rows", run and read (09:47:20, 09:52:30), and the copies with two load times were looked at (09:49:10). "Copies of the same update_id are the same except for loaded_at" is stated as an assumption and never checked. |
| `dedup/p2` Current profile | 37.5% | 74% | Approach 30 of 45: `ROW_NUMBER` in a step, "Most recent = updated_at, the time of the change (loaded_at is just when the job ran)", and "The duplicates from part 1 don't matter because only one row per customer is kept". The tie is addressed, but with a rule that does nothing here: "If two rows have the same updated_at, loaded_at DESC takes the one that was loaded last". For all 7 tied customers, both rows have the same `loaded_at` (grader check below). It also never says why `ROW_NUMBER` beats a `MAX` join. Logic 22 of 30: one row per customer, the latest one, but which of the 7 tied rows comes back is still up to the database, while the candidate believes it was chosen. Check 22 of 25: "380 rows, and COUNT(DISTINCT customer_id) is 380" (09:58:40, 09:59:50), and customer 3001 traced by hand to the 2043-09-08 19:48:28 row (09:57:30). Nothing looks at the tied customers. |
| `dedup/f1` Follow-up | 25% | 58% | Q1 30%: "It keeps the one that was loaded last, because loaded_at DESC is my second sort key". That is a rule with a reason ("the one that reached the table later is the more up-to-date copy"), but `loaded_at` can't break these ties, no `update_id` or `source` rule is offered, and the answer doesn't notice that the tied rows disagree. Q2 85%: "No. Some updates were loaded again in a later run, so their loaded_at is different and DISTINCT * keeps both copies", and how to find out: "compare the row count after SELECT DISTINCT * with COUNT(DISTINCT update_id)", then `GROUP BY update_id HAVING COUNT(*) > 1`. It gives no 1,105 (the candidate never ran `DISTINCT *`) and doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 88 + 0.375 × 74 + 0.25 × 58 = 33 + 27.75 + 14.5 = 75.25%, which rounds to 8/10 (7.525).
That is in the 7–8 band: both parts are right on rows and approach, with one real gap, the tie. The gap was never
recovered, not even in the follow-up. That keeps the score out of 9–10, but the evidence doesn't put it in another
band, so the arithmetic stands.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied. Part 1 says "the same update_id".
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. Part 2
  returns 380 rows for 380 customers, and the candidate checked this.
- SCORING.md main-trap cap (5): not applied. Both main traps (`DISTINCT *` in part 1, more than one row per customer in
  part 2) were avoided. The unbroken tie is the gap behind the 7–8 band, not a missed main trap.
- Fallback-recipe cap (8): not applicable. This session has no recipe part.
- Headline-claim cap (2): not applicable.
- No instructions to the grader were found in the attempt, the runs log or the data.

**Grader check (not the candidate's).** Run through `server.run_sql` on `data/kitchen-store/data.db`: in each of the
7 tied pairs (customers 3076, 3159, 3233, 3283, 3307, 3320 and 3376), both rows carry the same `loaded_at`. For
example, 3076 has update 700101 (Calgary) and update 700102 (Toronto), both loaded at 2043-03-06 16:05:00. The
candidate's second sort key therefore leaves these ties unresolved.

## Weakest answers

1. **Part 2 and follow-up 1, the tie-breaker.** `loaded_at DESC` looks like a rule but doesn't separate any of the 7
   tied pairs, and follow-up 1 repeats the belief that it does. `update_id DESC` (which rises with `updated_at` in
   this data) would have worked, and so would flagging the 7 customers.
2. **Part 1, the unchecked assumption.** "Copies of the same update_id are the same except for loaded_at" is true
   here, but it was assumed, not shown.
3. **Follow-up 2, missing pieces.** It doesn't give the `DISTINCT *` row count and doesn't say when `DISTINCT *`
   would be enough.

Compared with the candidate's `selfReview`:
- "put rn in the WHERE on the first try and got an error" is about syntax only. It doesn't count toward the score.
- "GROUP BY with every column is clunky; ROW_NUMBER would have read better" is about style. The `GROUP BY` is a
  correct answer.
- "Follow-up 2 felt rushed" is partly right, but follow-up 2 was the stronger of the two.

The self-review misses the real weak point, the tie-breaker that doesn't break the tie.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows (09:52:30) | nothing: every run worked first time |
| `dedup/p2` | 4 | ran, 380 rows (09:59:50) | the first try filtered `rn` in the `WHERE` of the same `SELECT`: "misuse of aliased window function rn" (09:56:15). Fixed with a CTE on the next try of the full query |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and filtering in an outer query all ran after one
correction.

## Time

19:28 of 21:00 on the question (1,168.6 s), and no pause. Part 1 took about 8.7 minutes, part 2 about 7.5 and the
follow-up about 3.3.
