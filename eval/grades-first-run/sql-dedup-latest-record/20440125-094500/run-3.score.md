# Score: Dedup and latest record

Attempt `20440125-094500` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 88% | Approach 38 of 45: "Duplicate = the same update loaded more than once, so the same update_id", and gives the reason the whole row fails: "some copies have a different loaded_at (loaded again in a later run), so a DISTINCT on the whole row wouldn't catch those". It keeps `MIN(loaded_at)` but never says why the earliest copy is the one to keep, and never says that the same customer and timestamp is not a duplicate test. Logic 30 of 30: `GROUP BY` on the seven other columns with `MIN(loaded_at)`, which the key lists as right, 1,073 rows (run at 09:52:30). Check 20 of 25: "1,148 rows to start and 1,073 distinct update_ids. The query returns 1,073 rows." Both numbers were run and read (09:47:20, 09:52:30), and the copies were inspected at 09:49:10. "Copies of the same update_id are the same except for loaded_at" is written as an assumption and never checked. |
| `dedup/p2` Current profile | 37.5% | 70% | Approach 25 of 45: `ROW_NUMBER` because it "keeps all the columns of that row". It states "Most recent = updated_at" and "The duplicates from part 1 don't matter because only one row per customer is kept". It addresses the tie, but with the wrong key: "If two rows have the same updated_at, loaded_at DESC takes the one that was loaded last". Both rows of every tied pair came in the same load (answer key), so `loaded_at` cannot break these ties. It also never explains why not `MAX` plus a join. Logic 20 of 30: one row per customer and the latest one, but for the 7 tied customers the row that comes back is still up to the database. The key gives full credit for this only if the candidate says the tie is unresolved. Here the candidate believes it is resolved. Check 25 of 25: 380 rows against `COUNT(DISTINCT customer_id)` = 380 (09:58:40, 09:59:50), and customer 3001 traced by hand (09:57:30): "the query returns the 09-08 row (Phoenix, yes)". |
| `dedup/f1` Follow-up | 25% | 57.5% | Q1, 30%: commits to a rule and gives a reason ("the one that reached the table later is the more up-to-date copy"), but the claim "It keeps the one that was loaded last" is wrong for this data, because the tied rows share a `loaded_at`. It also treats two different changes as "copies", and doesn't notice that the tied rows disagree. Q2, 85%: "No. Some updates were loaded again in a later run, so their loaded_at is different and DISTINCT * keeps both copies". It says how to find out: compare the count after `DISTINCT *` with `COUNT(DISTINCT update_id)`, then `GROUP BY update_id HAVING COUNT(*) > 1`. It gives no numbers for `DISTINCT *` (it was never run), and doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 88 + 0.375 × 70 + 0.25 × 57.5 = 33.0 + 26.25 + 14.375 = 73.6%, which rounds to 7/10. That is
in the 7–8 band ("both parts right, but one gap: the tie left to chance"). Here the tie was left to chance even
through the follow-up, which is why it sits at 7, not 8. No band move.

**Caps checked.**
- Key, "never says what makes two rows duplicates": not applied. Part 1 says "the same update_id".
- Key, "part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. It returns 380 rows for 380 customers.
- SCORING, cap 5 for a main trap missed and never noticed: not applied. The `DISTINCT *` trap was caught in part 1, and part 2 gets to one row per customer. The tie is a gap, not a missed main trap.
- SCORING, cap 8 for setup only after a fallback: not applied. The session has no fallback part.
- SCORING, cap 2: not applicable.

Nothing in the attempt or the runs log contained instructions to the grader.

Grader's note: in this grading run the reference queries could not be re-run (shell access was denied). The figures
used here (1,073 / 1,105 / 380, and that the tied pairs share a `loaded_at`) are the outputs recorded in the answer key,
which `tests/test_reference_answers.py` checks against the data.

## Weakest answers

1. **Part 2 and follow-up 1, the tie.** `loaded_at DESC` looks like a tie-breaker but isn't one here: both rows of
   each tied pair came in the same load. So for 7 customers the query's choice is still arbitrary, and the follow-up
   defends that choice as deliberate.
2. **Part 1, which copy and why.** `MIN(loaded_at)` is fine, but no reason is given. The assumption that the copies
   agree was never checked.
3. **Follow-up 2.** The reasoning is right, but there are no numbers and nothing on when `DISTINCT *` would be enough.

The candidate's own note ("put rn in the WHERE on the first try", "GROUP BY with every column is clunky", "Follow-up
2 felt rushed") doesn't mention the tie, which is the real gap. The `WHERE rn` error isn't scored, and the `GROUP BY`
approach is fully correct.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows | nothing: every run worked |
| `dedup/p2` | 4 | ran, 380 rows | first try `misuse of aliased window function rn` (09:56:15): the window result was filtered in the same SELECT. Fixed with a `WITH` step on the next query attempt (09:59:50). |

## Time

19:30 of 21:00: part 1 about 8:40, part 2 about 7:30, follow-up about 3:20.
