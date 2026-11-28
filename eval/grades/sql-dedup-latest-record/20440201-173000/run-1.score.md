# Score: Dedup and latest record

Attempt `20440201-173000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 93% | Approach 40 of 45: "Duplicates are rows with the same update_id… Comparing whole rows isn't enough, because a copy loaded in a later run has a different loaded_at", and says which copy survives ("keep the first load, which is the original"); it never says that the same customer and the same `updated_at` is not a duplicate test. Logic 30 of 30: one row per `update_id`, all eight columns, 1,073 rows (run at 17:36:45). Check 23 of 25: counts run and read, 1,148 rows and 1,073 ids (17:31:40), `DISTINCT *` at 1,105 (17:33:00), and the query's 1,073 matched against them; nothing checks that the copies of an id agree. |
| `dedup/p2` Current profile | 37.5% | 35% | Approach 15 of 45: "MAX(updated_at) per customer… join back… Simpler than a window function", with "Most recent = updated_at, not loaded_at" stated well, but "The duplicates don't matter here" is wrong for a join (every copy of the latest row comes back), and ties are never mentioned. Logic 10 of 30: the right latest time, but the run at 17:51:30 returned 423 rows for 380 customers, the key's "classic miss". Check 10 of 25: customer 3001 traced by hand and run (17:48:20), but no row count against customers; the first 25 rows shown at 17:51:30 already repeat customers 3010, 3012 and 3014, and nothing in the attempt mentions it. |
| `dedup/f1` Follow-up | 25% | 67% | Question 1 (45%): wrong about its own query, "my query gives one record per customer; if two have exactly the same updated_at, it's whichever row the join hits first" (the join keeps both); the rule is right and reasoned, "add update_id as a tie-breaker, since ids are assigned as changes come in", but it doesn't say `loaded_at` can't help or that the tied rows disagree. Question 2 (90%): strong, with its own run numbers, "DISTINCT * leaves 1,105 rows but there are 1,073 update_ids… loaded_at is different", and how to find out; it doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 93 + 0.375 × 35 + 0.25 × 67 = 34.875 + 13.125 + 16.75 = 64.75%, which rounds to 6/10.
That is in the 5–6 band (the right shape, one main trap missed: 423 rows in part 2), which fits the evidence.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied, part 1 says it ("the same update_id").
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": **applied, cap 5.** The
  query returned 423 rows for 380 customers, and the follow-up says the opposite ("my query gives one record per
  customer"). The SCORING.md cap for a result the candidate could have seen was wrong (more rows than entities) applies
  for the same reason.
- Fallback-recipe cap (8): not applicable, the session has no recipe part.
- Nothing in the attempt or the runs log addressed the grader.

Final: 6, capped to **5/10**.

## Weakest answers

1. **Part 2, 423 rows for 380 customers.** The `MAX` join brings back both copies of a reloaded latest row and both
   rows of each of the 7 same-second ties. The duplicates were visible in the shown output and were never counted.
2. **Follow-up 1, what its own query does.** It says the join keeps one row on a tie; it keeps both. The
   `update_id` tie-breaker it proposes is the right rule, but it came only with the prompt and was never put into
   the query.
3. **Part 2, "the duplicates don't matter here".** True of the maximum time, not of the join that uses it.

The candidate's own note names "tried QUALIFY first" (part 1), "lost my thread after the pause in part 2" and
"wasn't completely sure which row the join keeps on a tie". The third is the real problem and the second is near it;
the first is syntax only, and cost one run (17:35:20) before the `WITH` version ran.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | `QUALIFY` at 17:35:20 gave `near "ROW_NUMBER": syntax error`; the `WITH` step with `rn = 1` in the outer query ran on the next try |
| `dedup/p2` | 2 | ran, 423 rows | nothing: both runs worked first time (the result is wrong, not the syntax) |

Close to running: `WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the outer filter all ran after one
dialect slip.

## Time

20:30 of 21:00 (5:30 paused, not counted). Part 1 took about 8 minutes, part 2 about 9.5, and the follow-up about 3.
