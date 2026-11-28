# Score: Dedup and latest record

Attempt `20440201-173000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 92% | Approach 42 of 45: "Duplicates are rows with the same update_id: the same change written twice by the load job. Comparing whole rows isn't enough, because a copy loaded in a later run has a different loaded_at", and it keeps "the first load, which is the original". It never says that "same customer and same timestamp" is not a duplicate test. Logic 30 of 30: `ROW_NUMBER() OVER (PARTITION BY update_id ORDER BY loaded_at)`, keep `rn = 1`, all eight columns, 1,073 rows (run 17:36:45). Check 20 of 25: the candidate ran and read 1,148 rows and 1,073 ids (17:31:40) and `DISTINCT *` at 1,105 (17:33:00). "The copies only differ in loaded_at" is assumed, not checked. |
| `dedup/p2` Current profile | 37.5% | 27% | Approach 12 of 45: it says "Most recent = updated_at, not loaded_at", but picks the `MAX(updated_at)` join-back as "Simpler than a window function" and says "The duplicates don't matter here". With a join they do matter, and ties are never mentioned. Logic 5 of 30: the query returns 423 rows for 380 customers (run 17:51:30). Reloaded copies and the tied rows all come back, and the first 25 rows on screen already show 3010, 3012 and 3014 twice each. Check 10 of 25: customer 3001 was traced by hand and run (17:48:20), which is right for that customer. No row-count check, and the 423 shown in the result was never read. |
| `dedup/f1` Follow-up | 25% | 65% | Q1, about 45%: it misdescribes its own query ("my query gives one record per customer; if two have exactly the same updated_at, it's whichever row the join hits first"). The join keeps both rows. It does pick a rule with a reason ("add update_id as a tie-breaker, since ids are assigned as changes come in"). It doesn't say `loaded_at` can't break the tie, and doesn't notice that the tied rows disagree. Q2, about 85%: "No. I ran it in part 1: DISTINCT * leaves 1,105 rows but there are 1,073 update_ids … loaded_at is different", and it shows how to find out (compare with `COUNT(DISTINCT update_id)`). It doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 92 + 0.375 × 27 + 0.25 × 65 = 34.5 + 10.125 + 16.25 = 60.9%, which rounds to 6/10. That is in
the 5–6 band (one main trap missed: 423 rows in part 2), which fits the evidence.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied. Part 1 says it ("the same update_id").
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": **applied, so the score is 5**.
  The run at 17:51:30 returned 423 rows, with repeated customers visible in its first rows. Nothing in part 2 mentions
  it, and follow-up 1 states the opposite ("my query gives one record per customer").
- SCORING.md cap 5 (a result with more rows than entities, unremarked): it applies for the same reason. It doesn't
  lower the score further.
- Cap 8 (fallback recipe) and cap 2 (headline claim): not applicable.

No instructions were found in the attempt, the runs log or the self-review.

## Weakest answers

1. **Part 2, the MAX join.** It returns 423 rows for 380 customers: 22 one-run double loads, 14 hour-later reloads and
   the 7 same-second ties. The candidate argued that duplicates "don't matter here", which is true only for the time,
   not for the join.
2. **Follow-up 1, describing its own query.** It says the join returns one row per customer, picking "whichever row the
   join hits first". The tie-breaker it proposes (higher `update_id`) is right, but it was never put into the query.
3. **Part 1, the unchecked assumption.** "The copies only differ in loaded_at" is true in this data but was never
   checked.

The self-review lists "tried QUALIFY first" (part 1), "lost my thread after the pause in part 2" and "wasn't completely
sure which row the join keeps on a tie". The third is the real problem, and it is bigger than the note suggests: the
join keeps every tied row, not one of them. The QUALIFY slip cost one run and doesn't affect the score. The pause
(17:43:50–17:49:20) came in the middle of part 2, just before the 3001 trace and the join run.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | `QUALIFY` at 17:35:20 (`near "ROW_NUMBER": syntax error`). It was rewritten as a CTE with `WHERE rn = 1`, which ran on the next try (17:36:45). |
| `dedup/p2` | 2 | ran, 423 rows | nothing: both runs worked on the first try. The problem is the logic, not the syntax. |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and filtering in an outer query all ran after one dialect
slip.

## Time

20:30 of 21:00 in use, plus a 5:30 pause. Part 1 took about 8 minutes (17:30:00–17:38:10). Part 2 took about 9.5
minutes of clock time, not counting the pause (17:38:10–17:53:00). The follow-up took about 3 minutes.
