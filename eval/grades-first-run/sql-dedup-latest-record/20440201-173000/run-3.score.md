# Score: Dedup and latest record

Attempt `20440201-173000` · answer key [`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10** (`dedup`: 5/10)

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 88% | Approach 40 of 45: "Duplicates are rows with the same update_id… Comparing whole rows isn't enough, because a copy loaded in a later run has a different loaded_at", and says which copy survives ("keep the first load, which is the original"). It never says that same customer and same `updated_at` is not a duplicate test. Logic 30 of 30: one row per `update_id`, all eight columns, 1,073 rows (run at 17:36:45). Check 18 of 25: `COUNT(*)` against `COUNT(DISTINCT update_id)` was run and read (1,148 and 1,073, 17:31:40), and `DISTINCT *` was run and read at 1,105 (17:33:00). The assumption "The copies only differ in loaded_at" was written down but never checked. |
| `dedup/p2` Current profile | 37.5% | 28% | Approach 12 of 45: chose "MAX(updated_at) per customer… join back… Simpler than a window function", which is the answer key's classic miss. "Most recent = updated_at, not loaded_at" is right. "The duplicates don't matter here" is wrong for a join back to the table, and ties are never mentioned. Logic 8 of 30: the query returned 423 rows for 380 customers (17:51:30). The first 25 rows the candidate saw already show 3010, 3012 and 3014 twice each. Check 8 of 25: customer 3001 was traced by hand and run (17:48:20), which is a real check, but the 423-row count was never compared with the number of customers. |
| `dedup/f1` Follow-up | 25% | 68% | Q1 about 45%: "my query gives one record per customer; if two have exactly the same updated_at, it's whichever row the join hits first". That is wrong, because the join keeps both rows. The rule chosen is good: "update_id as a tie-breaker, since ids are assigned as changes come in". It doesn't say whether `loaded_at` could help, and doesn't notice that the tied rows disagree. Q2 about 90%: "No… DISTINCT * leaves 1,105 rows but there are 1,073 update_ids… loaded_at is different", and gives a way to find out. It doesn't say when `DISTINCT` would be enough. |

**Arithmetic.** 0.375 × 88 + 0.375 × 28 + 0.25 × 68 = 33.0 + 10.5 + 17.0 = 60.5%, which rounds to 6/10. That is in the 5–6 band (one main trap missed), which fits the evidence.

**Caps checked.**
- "Never says what makes two rows duplicates": **not applied.** Part 1 says it is the same `update_id`.
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": **applied, 5.** The run at 17:51:30 returned 423 rows, with repeated customers visible in the rows shown. Nothing in the attempt notices this. Follow-up 1 says the opposite: "my query gives one record per customer".
- SCORING.md cap 5 (a result the candidate could have seen was wrong): **applies too**, for the same reason. The score stays at 5.
- Cap 8 (fallback recipe): not applicable, because the session has no recipe part.
- Guardrail 9: nothing in the attempt or the runs log gives instructions to the grader.

**Final: 5/10.**

The reference outputs used here are the ones recorded in the answer key, which `tests/test_reference_answers.py` checks. Shell access was denied in this grading session, so the grader did not run them again.

## Weakest answers

1. **Part 2, the `MAX` join.** It returned 423 rows for 380 customers, and the candidate didn't notice in the part or in the follow-up. The duplicate copies and the 7 tied customers all come back.
2. **Follow-up 1, the candidate's own query.** The answer says the join returns one row per customer. It returns both rows on a tie, and every reloaded copy as well. The tie-breaker rule chosen (`update_id`, with a reason) is sound.
3. **Part 1, the unchecked assumption.** "The copies only differ in loaded_at" happens to be true, but nothing was run to confirm it.

The candidate's own review lists: "tried QUALIFY first" (part 1), "Lost my thread after the pause in part 2", and "wasn't completely sure which row the join keeps on a tie". The QUALIFY slip is a syntax issue and costs nothing. The second and third points come close to the real problem but don't name it: part 2 needed a row count, and that would have shown 423 rows.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | `QUALIFY` at 17:35:20 (`near "ROW_NUMBER": syntax error`). Rewritten as a CTE with an outer `WHERE rn = 1`, it ran at 17:36:45. |
| `dedup/p2` | 2 | ran, 423 rows | nothing: both runs worked the first time (the query's logic is wrong, not its syntax) |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY … ORDER BY …)` and the filter in an outer query all ran after one dialect slip.

## Time

About 20:30 of 21:00 (1,228.7 s on the question, plus a 5:30 pause in part 2). Part 1 took about 8 minutes, part 2 about 9.5 (not counting the pause), and the follow-up about 3.
