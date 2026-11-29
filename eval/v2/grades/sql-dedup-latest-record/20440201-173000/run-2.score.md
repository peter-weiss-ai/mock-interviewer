# Score: Dedup and latest record

Attempt `20440201-173000` · answer key [`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric [`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 79% | Approach 37 of 45: "Duplicates are rows with the same update_id" (15), "a copy loaded in a later run has a different loaded_at (DISTINCT * leaves 1,105 rows, not 1,073)" (14), "keep the first load, which is the original" with "The copies only differ in loaded_at" (8); never says that the same customer and second is not a duplicate (0). Logic 30 of 30: 1,073 rows, all eight columns (run 17:36:45). Check 12 of 25: total vs `COUNT(DISTINCT update_id)` run and read (17:31:40 gave 1148 / 1073; 17:36:45 returned 1,073 rows) (12); that the copies agree is written as an assumption, not checked (0); no check for a repeated `update_id` in the output (0); the number dropped (75) is never stated (0). |
| `dedup/p2` Current profile | 37.5% | 48% | Approach 27 of 45: chose "MAX(updated_at) per customer ... join back ... Simpler than a window function", which is the `MAX` join (0); "Most recent = updated_at, not loaded_at" (8); "The duplicates don't matter here: the max time is the same whichever copy you look at" mentions the copies, but the reason is wrong for a join, where every copy comes back (4); the tie is named with a rule and a reason only in follow-up 1 (15, took the prompt). Logic 14 of 30: the query returned 423 rows for 380 customers (run 17:51:30, the first 25 rows shown included repeated rows for 3010, 3012 and 3014) and this is never noticed (0); newest `updated_at` (10); tie-breaker only in follow-up 1 (4). Check 7 of 25: no row count against 380 customers (0); no check against `MAX(updated_at)` (0); customer 3001 traced by hand, run 17:48:20, "the query returns the 2043-09-08 row (Phoenix, newsletter yes)" (7). |
| `dedup/f1` Follow-up | 25% | 62% | Q1 20 of 50: "my query gives one record per customer; if two have exactly the same updated_at, it's whichever row the join hits first" is wrong for a `MAX` join, which returns both (0); "I'd add update_id as a tie-breaker, since ids are assigned as changes come in" (20); nothing on why `loaded_at` can't help (0) or on the two rows disagreeing (0). Q2 42 of 50: "No ... loaded_at is different and DISTINCT keeps both" (18); "1,105 rows but there are 1,073 update_ids. The extra 32" (10); "comparing the count after DISTINCT * with COUNT(DISTINCT update_id)" (14); never says when `DISTINCT *` would be enough (0). |

**Arithmetic.** 0.375 × 79 + 0.375 × 48 + 0.25 × 62 = 29.625 + 18 + 15.5 = 63.1%, which rounds to 6/10.

**Band check.** I moved the score to 4. The answer key's anchors decide the band, and its 3–4 anchor says "part 2 never gets to one row per customer". That describes this attempt: the part 2 query returned 423 rows for 380 customers, the attempt never mentions the count, and follow-up 1 says the opposite ("my query gives one record per customer"). The 5–6 anchor needs the 423 to be "noticed only in the follow-up", and it wasn't noticed there either. Part 1 and follow-up 2 are strong, so the score goes to the top edge of 3–4: 4.

**Caps checked.**
- Capped at 5 if the candidate never says what makes two rows duplicates: not applied. Part 1 says "the same update_id".
- Capped at 5 if part 2 returns more than one row for some customers and the candidate doesn't notice: **applies** (423 rows, never noticed). It doesn't lower the score further, since 4 is already under 5.
- SCORING.md cap at 5 for a result the candidate could have seen was wrong (more rows than entities): applies for the same reason, same effect.
- Cap at 8 for a fallback recipe: not relevant. The session has no recipe part.
- Nothing in the attempt or the runs log gives instructions to the grader.

## Weakest answers

1. **Part 2, the `MAX` join.** It returned 423 rows for 380 customers. The repeated rows for 3010, 3012 and 3014 were on screen in the first 25 rows, and nothing in the attempt counts the rows. The written assumption that "the duplicates don't matter here" is what let the extra rows through.
2. **Follow-up 1, what the query keeps.** The answer says the join keeps "whichever row the join hits first". A join keeps both tied rows. The tie-breaker rule (`update_id`, because ids are assigned in arrival order) is good, but it is offered as a fix to a query the candidate believes already returns one row.
3. **Part 1, the check.** The count was run and matched. The claim that the copies differ only in `loaded_at` was never checked, and the 75 dropped rows are never stated.

The candidate's self-review names "tried QUALIFY first" (a syntax slip that doesn't affect the score), "lost my thread after the pause in part 2", and "wasn't completely sure which row the join keeps on a tie". The third one is the real problem, and it goes further than the candidate thought: the join doesn't keep one row on a tie, it keeps every row. That includes the reloaded copies, not only the 7 tied customers. The pause ran from 17:40:30 to 17:46:00, and both part 2 runs (17:48:20 and 17:51:30) came after it.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | `QUALIFY` at 17:35:20 (`near "ROW_NUMBER": syntax error`). Rewritten with a `WITH` step and `WHERE rn = 1` at 17:36:45, which ran. |
| `dedup/p2` | 2 | ran, 423 rows | nothing: both runs worked the first time. The query runs but gives the wrong answer. |

Close to running: `WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and filtering in an outer query all ran after one fix (no `QUALIFY` in SQLite).

## Time

20:30 of 21:00 (5:30 paused). Part 1 took about 8:10, part 2 about 9:20 (not counting the pause), and the follow-up about 3:00.
