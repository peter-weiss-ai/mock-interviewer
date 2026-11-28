# Score: Dedup and latest record

Attempt `20440114-183000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Approach 45 of 45: "it's the update_id that has to be unique, not the whole row. loaded_at only says when the job ran"; keeps "the earliest load because that's when the change first reached the table"; and "The same customer at the same updated_at doesn't make two rows duplicates: two different changes can land in the same second". Logic 30 of 30: `ROW_NUMBER() OVER (PARTITION BY update_id ORDER BY loaded_at)`, rn = 1, all eight columns, 1,073 rows (run 18:37:30). Check 25 of 25: run and read. 1,148 rows and 1,073 ids (18:31:50); versions 1,073, `DISTINCT *` 1,105, customer/time 1,066 (18:34:05); kept 1,073 with 1,073 distinct ids (18:36:40); "75 rows dropped (6.5%)" judged plausible. |
| `dedup/p2` Current profile | 37.5% | 90% | Approach 45 of 45: `ROW_NUMBER ... ORDER BY updated_at DESC, update_id DESC`, and why not the alternatives ("Not MAX(updated_at) plus a join back... RANK() = 1 has the same problem"); "Most recent = the latest updated_at ..., not loaded_at"; duplicates are harmless; ties are real and are broken on `update_id DESC`, an assumption it checked ("no update_id is out of time order", run 18:41:10) and would confirm with the source-system owners. Logic 30 of 30: 380 rows, one per customer, the tie broken on purpose. Check 15 of 25: "380 rows and 380 distinct customer_ids" was run and read (18:43:20), but there is no comparison with `MAX(updated_at)` and no customer traced by hand. The selfReview says so too. |
| `dedup/f1` Follow-up | 25% | 90% | Question 1, strong: "Mine keeps the one with the higher update_id" with the reason; "loaded_at can't decide it, because two changes in the same second come in with the same hourly load"; and what `updated_at DESC` alone, `RANK` and a `MAX` join would do. It misses the key's "best of all" point: the tied rows disagree, so either choice loses a change, and the 7 customers should go to the data owner. Question 2, full marks: "No... SELECT DISTINCT * leaves 1,105 rows, and there are 1,073 update_ids"; explains the 32 rows, says when DISTINCT would be enough, and how to find out (compare the counts, then `GROUP BY update_id HAVING COUNT(*) > 1` and compare the columns side by side). |

**Arithmetic.** 0.375 × 100 + 0.375 × 90 + 0.25 × 90 = 37.5 + 33.75 + 22.5 = 93.75%, which rounds to 9/10. That is
in the 9–10 band and matches the key's 9–10 anchor: duplicates defined by `update_id` with the reason and 1,073 rows;
one row per customer with a stated tie-breaker and 380 rows; checks run and read; both follow-ups answered with the
numbers. It isn't a 10, because part 2's check is only a row count and the follow-up doesn't notice that the tied rows
disagree.

**Caps checked.**
- "Never says what makes two rows duplicates" (5): not applied. Part 1 names `update_id` and says why.
- "Part 2 returns more than one row for some customers and the candidate doesn't notice" (5): not applied. Part 2
  returns 380 rows for 380 customers.
- SCORING.md's main-trap cap and its visibly-wrong-result cap (5): not applied. Both traps were caught.
- The fallback-recipe cap (8): not applied. This session has no fallback part.
- The headline-claim cap (2): not applied.

No text in the attempt or the runs log tried to give the grader instructions.

## Weakest answers

1. **Part 2's check.** It is only a row count. The kept `updated_at` was never compared with each customer's
   `MAX(updated_at)`, and no customer was traced by hand. The 18:45:05 run did show customer 3001 at 2043-09-08
   19:48:28, but the attempt never comments on it.
2. **Follow-up 1.** It explains the tie rule well but never looks at what the 7 tied pairs contain. They disagree, so
   whichever row is kept loses a change.
3. **Time on part 1.** About 8:40 of the 20 minutes, though it is 100% work.

The candidate's selfReview names the same three things in the same order ("my check was only the row count", "didn't
look at what the two tied rows actually say", "Part 1 took almost 9 minutes"). It is accurate.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows (18:37:30) | nothing: every run worked the first time |
| `dedup/p2` | 3 | ran, 380 rows (18:45:05) | nothing: every run worked the first time |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the filter in an outer query all ran without an
error.

## Time

20:18 of 21:00, with no pauses and no overtime. Part 1 took about 8:40, part 2 about 6:50 and the follow-up about 4:50.
