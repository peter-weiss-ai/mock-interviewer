# Score: Dedup and latest record

Attempt `20440201-173000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10** (capped; 7/10 before the cap)

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 90% | Approach 40 of 45: "Duplicates are rows with the same update_id", says why the whole row is the wrong test ("a copy loaded in a later run has a different loaded_at"), and which copy survives ("keep the first load, which is the original"). It never says that the same customer and time is not a duplicate test. Logic 30 of 30: `ROW_NUMBER` by `update_id` ordered by `loaded_at`, all eight columns, 1,073 rows (run at 17:36:45). Check 20 of 25: counts run and read (17:31:40 gives 1,148 and 1,073; 17:33:00 gives `DISTINCT *` = 1,105), and the output matches 1,073. "The copies only differ in loaded_at" is assumed but never checked. |
| `dedup/p2` Current profile | 37.5% | 38% | Approach 20 of 45: `MAX(updated_at)` joined back, picked as "Simpler than a window function"; "Most recent = updated_at, not loaded_at" is stated, but "The duplicates don't matter here" is wrong for a join, and ties are never mentioned in the part. The `update_id` tie-breaker given in follow-up 1 is credited here (it took the prompt). Logic 8 of 30: the latest time per customer is right, but the query returns 423 rows for 380 customers (run at 17:51:30, `rowCount` 423, with customers 3010, 3012 and 3014 appearing twice in the first 25 rows shown). Check 10 of 25: customer 3001 traced by hand (17:48:20), but no row count against customers, so the 423 went unread. |
| `dedup/f1` Follow-up | 25% | 68% | Question 1, 45%: chooses `update_id` with a reason ("ids are assigned as changes come in, so the bigger id is the later one"), but misdescribes the candidate's own query ("my query gives one record per customer ... whichever row the join hits first"): the join keeps both rows. It doesn't say `loaded_at` can't help or that the tied rows disagree. Question 2, 90%: "No ... DISTINCT * leaves 1,105 rows but there are 1,073 update_ids. The extra 32 are copies loaded again in a later run", and how to find out (compare with `COUNT(DISTINCT update_id)`). It doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 90 + 0.375 × 38 + 0.25 × 68 = 33.75 + 14.25 + 17 = 65.0%. That rounds to 7/10 (halves round up).
On the band check, the evidence fits the anchors' 5–6 description better ("423 ... rows in part 2"), but the caps below
decide the score anyway.

**Caps checked.**
- "Never says what makes two rows duplicates": **not applied**. Part 1 says it ("the same update_id").
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": **applied, 5**. The run at
  17:51:30 returned 423 rows for 380 customers, and the duplicated customers were among the rows shown. Nothing in
  the attempt mentions it, and follow-up 1 says the opposite ("my query gives one record per customer").
- SCORING.md's "result the candidate could have seen was wrong": **applied, 5** (the same evidence).
- Recipe cap (8): not relevant. This session has no fallback part.
- Final: **5/10**.

The attempt contains no instructions aimed at the grader.

## Weakest answers

1. **Part 2, 423 rows never noticed.** The `MAX` join brings back every reloaded copy of a latest record and both rows
   of each same-second tie. A count of rows against `COUNT(DISTINCT customer_id)` would have caught it.
2. **Follow-up 1, the description of the candidate's own query.** "whichever row the join hits first" is wrong: a join
   picks nothing and returns both. The `update_id` tie-breaker is right, but there was no `ROW_NUMBER` to attach it to.
3. **Part 2, "The duplicates don't matter here".** That is true for the max time but not for the rows the join returns.

The candidate's self-review names "tried QUALIFY first" (part 1), "Lost my thread after the pause in part 2" and "wasn't
completely sure which row the join keeps on a tie". The third is the real problem, and it was larger than
uncertainty. The first cost one run and no points. The pause (17:40:30 to 17:46:00, 330 s) falls inside part 2, which
is where the gaps are.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | one `QUALIFY` attempt (17:35:20, `near "ROW_NUMBER": syntax error`), fixed with a CTE on the next run |
| `dedup/p2` | 2 | ran, 423 rows | nothing syntactic: both runs worked first time. The result was wrong, not the syntax |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and filtering in an outer query ran after one `QUALIFY` slip.

## Time

About 20:29 on the question (1,228.7 s), plus a 5.5-minute pause, with no overtime. Part 1 took about 8 minutes, part 2
about 15 (including the pause), and the follow-up about 3.
