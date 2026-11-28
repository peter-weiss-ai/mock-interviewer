# Score: Dedup and latest record

Attempt `20440201-173000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 90% | Approach 40 of 45: "Duplicates are rows with the same update_id ... Comparing whole rows isn't enough, because a copy loaded in a later run has a different loaded_at", and says which copy survives ("keep the first load, which is the original"). Never says that same customer and same `updated_at` is not a duplicate test. Logic 30 of 30: one row per `update_id`, all eight columns, 1,073 rows (run at 17:36:45). Check 20 of 25: counts run and read, 1,148 rows and 1,073 ids (17:31:40), `DISTINCT *` at 1,105 (17:33:00), and the output matched 1,073. "The copies only differ in loaded_at" is written as an assumption, never checked. |
| `dedup/p2` Current profile | 37.5% | 33% | Approach 15 of 45: `MAX(updated_at)` per customer joined back, "Simpler than a window function." States "Most recent = updated_at, not loaded_at", but "The duplicates don't matter here" is wrong for a join back, which returns every copy, and ties are never mentioned in the part. Logic 10 of 30: the latest record's values are right, but the query returns 423 rows (run at 17:51:30, rows for customers 3010, 3012 and 3014 each appear twice in the first 25 shown), not one per customer. Check 8 of 25: customer 3001 traced by hand and run (17:48:20), matching "2043-09-08 19:48:28"; no row count compared with the number of customers, so the 423 went unread. |
| `dedup/f1` Follow-up | 25% | 68% | Question 1, about 45%: chooses a rule with a reason ("I'd add update_id as a tie-breaker, since ids are assigned as changes come in"), but misdescribes its own query: "my query gives one record per customer; if two have exactly the same updated_at, it's whichever row the join hits first." A join back keeps both tied rows. Doesn't note that `loaded_at` can't break the tie or that the tied rows disagree. Question 2, about 90%: "No ... DISTINCT * leaves 1,105 rows but there are 1,073 update_ids. The extra 32 are copies loaded again in a later run", plus how to find out (compare with `COUNT(DISTINCT update_id)`), using numbers it ran. It doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 90 + 0.375 × 33 + 0.25 × 68 = 33.75 + 12.375 + 17 = 63.1%, which rounds to 6/10. That is in
the 5–6 band, which fits the evidence: part 1 is strong, and part 2 misses its main trap (the key's "423 rows for 380
customers" row).

**Caps checked.**
- "Capped at 5 if the candidate never says what makes two rows duplicates": not applied. Part 1 says it is the same `update_id`.
- "Capped at 5 if part 2 returns more than one row for some customers and the candidate doesn't notice": **applied.**
  The run at 17:51:30 returned 423 rows, and the duplicated customers were in the rows shown. Nothing in the attempt
  mentions it, and follow-up 1 says the query "gives one record per customer".
- SCORING.md's general caps: the 5 cap for a visibly wrong result (more rows than entities) applies for the same
  reason. The 8 cap (fallback recipe) doesn't apply, because this session has no recipe part. The 2 cap doesn't apply.

Final: 6 capped to **5/10**.

Nothing in the attempt or the runs log gives instructions to the grader. Reference results are the ones recorded in
the answer key. Shell access was denied in this grading run, so the reference queries weren't run again here. The
candidate's own runs (1,148 / 1,073 / 1,105 / 423) match the key's numbers.

## Weakest answers

1. **Part 2, the join back.** It returned 423 rows for 380 customers (customer count from the key), and the
   candidate ran it but never compared the count. Two things caused it: reloaded copies of a latest record ("the
   duplicates don't matter here") and the 7 tied customers.
2. **Follow-up 1, describing its own query.** "whichever row the join hits first" is wrong: a join keeps every match.
   The `update_id` tie-breaker and its reason are good.
3. **Part 1, an unchecked assumption.** "The copies only differ in loaded_at" is true in this data, but it was
   assumed, not checked.

The candidate's `selfReview`: "tried QUALIFY first" is a syntax slip that doesn't affect the score. "Lost my thread
after the pause in part 2" matches the biggest loss. "wasn't completely sure which row the join keeps on a tie" is a
fair instinct: the join keeps both rows, and that was the gap.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | one `near "ROW_NUMBER": syntax error` from `QUALIFY` (17:35:20), fixed on the next try with a `WITH` step and an outer `WHERE rn = 1` |
| `dedup/p2` | 2 | ran, 423 rows | nothing: both runs worked. The result is wrong, but the syntax isn't the problem |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and filtering in an outer query all ran after one slip.

## Time

20:30 of 21:00 on the clock (26:00 wall time minus a 5:30 pause). Part 1 took about 8:10, part 2 about 9:20 after
the pause, and the follow-up about 3:00.
