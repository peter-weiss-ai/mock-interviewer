# Score: Dedup and latest record

Attempt `20440201-173000` · answer key [`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 90% | Approach 40 of 45: "Duplicates are rows with the same update_id: the same change written twice by the load job. Comparing whole rows isn't enough, because a copy loaded in a later run has a different loaded_at", and keeps "the first load, which is the original". It does not say that "same customer and same timestamp" is not a duplicate test. Logic 30 of 30: `ROW_NUMBER` over `update_id` by `loaded_at`, all eight columns, 1,073 rows (17:36:45). Check 20 of 25: ran and read 1,148 rows and 1,073 ids (17:31:40) and `DISTINCT *` at 1,105 (17:33:00), and the final count matched. It assumed, but never checked, that "the copies only differ in loaded_at". |
| `dedup/p2` Current profile | 37.5% | 28% | Approach 12 of 45: chose "MAX(updated_at) per customer ... join back ... Simpler than a window function", which is the classic miss. It does state "Most recent = updated_at, not loaded_at", but "The duplicates don't matter here" is wrong for a join-back, and ties are never mentioned. Logic 8 of 30: the query returns 423 rows for 380 customers (run at 17:51:30, `rowCount` 423). Customers 3010, 3012 and 3014 show twice in the first 25 rows the candidate saw. Check 8 of 25: customer 3001 was traced by hand and matches (17:48:20), but there is no row count against `COUNT(DISTINCT customer_id)`, and the 423 went unread. |
| `dedup/f1` Follow-up | 25% | 67% | Q1 (about 45%): "my query gives one record per customer; if two have exactly the same updated_at, it's whichever row the join hits first". That is wrong, because the join keeps both rows. It does pick a rule with a reason: "add update_id as a tie-breaker, since ids are assigned as changes come in". It doesn't plan to confirm that assumption, doesn't say `loaded_at` can't break these ties, and doesn't notice that the tied rows disagree. Q2 (about 90%): "No ... DISTINCT * leaves 1,105 rows but there are 1,073 update_ids", explains the 32 reloads, and says how to find out by comparing the counts. It doesn't say when `DISTINCT` would be enough. |

**Arithmetic.** 0.375 × 90 + 0.375 × 28 + 0.25 × 67 = 33.75 + 10.5 + 16.75 = 61.0%, which rounds to 6/10. That sits in the 5–6 band ("one main trap missed: ... 423 ... rows in part 2"), which fits the evidence.

**Caps checked.**
- "Capped at 5 if the candidate never says what makes two rows duplicates": not applied. Part 1 defines it by `update_id`.
- "Capped at 5 if part 2 returns more than one row for some customers and the candidate doesn't notice": **applied**. The query that was run returned 423 rows for 380 customers, and the follow-up still says "my query gives one record per customer". The SCORING.md cap for "more rows than entities ... and nothing in the attempt says so" applies on the same evidence.
- The cap of 8 for a fallback recipe doesn't apply because the session has no recipe part.
- Nothing in the attempt or the runs log contains instructions to the grader.

**Final: 6 capped to 5/10.**

## Weakest answers

1. **Part 2, the MAX join.** It returns 423 rows (each duplicate copy of a latest record, plus both rows of the 7 same-second ties). The run showed it, and the repeated customers were in the visible rows.
2. **Follow-up 1.** The candidate believes the join keeps one row on a tie ("whichever row the join hits first"), when it keeps both. The `update_id` tie-breaker is a good rule, but it's attached to a query that can't use it as written.
3. **Part 2, "the duplicates don't matter here".** This is true for a `ROW_NUMBER` pick and false for a join-back. It is the assumption that let the 423 through.

The candidate's self-review lists "tried QUALIFY first" (a syntax slip, which costs nothing), "lost my thread after the pause in part 2" (the 5.5-minute pause did fall inside part 2) and "wasn't completely sure which row the join keeps on a tie". The third comes closest to the real gap but understates it: the join keeps every tied row, and the 423-row result already showed that.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | One `QUALIFY` attempt (17:35:20, `near "ROW_NUMBER": syntax error`). It was rewritten with a CTE and an outer `WHERE rn = 1`, which ran on the next try. |
| `dedup/p2` | 2 | ran, 423 rows | nothing: both runs worked first time. The result is wrong, not the syntax. |

## Time

20:30 of 21:00 on the clock (26:00 wall time minus a 5:30 pause). Part 1 took about 8:10, part 2 about 9:20 after the pause, and the follow-up about 3:00.
