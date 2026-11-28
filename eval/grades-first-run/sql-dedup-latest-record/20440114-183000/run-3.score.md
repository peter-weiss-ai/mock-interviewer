# Score: Dedup and latest record

Attempt `20440114-183000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Approach 45 of 45: "it's the update_id that has to be unique, not the whole row. loaded_at only says when the job ran", says which copy survives and why ("I keep the earliest load because that's when the change first reached the table"), and that "The same customer at the same updated_at doesn't make two rows duplicates". Logic 30 of 30: `ROW_NUMBER() OVER (PARTITION BY update_id ORDER BY loaded_at)`, `rn = 1`, all eight columns, 1,073 rows (18:37:30). Check 25 of 25: run and read: 1,148 rows / 1,073 ids / no NULL ids (18:31:50); 1,105 for `DISTINCT *`, 1,073 versions without `loaded_at`, so the copies agree, and 1,066 customer/time pairs (18:34:05); 1,073 kept with 1,073 distinct ids (18:36:40); "75 rows dropped (6.5%)" judged plausible. |
| `dedup/p2` Current profile | 37.5% | 90% | Approach 45 of 45: `ROW_NUMBER ... ORDER BY updated_at DESC, update_id DESC`, and why not the alternatives ("Not MAX(updated_at) plus a join back ... RANK() = 1 has the same problem"); "Most recent = the latest updated_at ... not loaded_at"; duplicates harmless because "the copies match on every column I return"; the tie broken on purpose, with the assumption checked (0 ids out of time order, 18:41:10) and "I'd still confirm that with the people who run the systems". Logic 30 of 30: 380 rows, one per customer, latest first, tie decided. Check 15 of 25: "380 rows and 380 distinct customer_ids" was run and read (18:43:20), but the kept `updated_at` was never compared with `MAX(updated_at)` and no customer was traced by hand. |
| `dedup/f1` Follow-up | 25% | 90% | Question 1 (about 80%): says what its own query keeps ("the one with the higher update_id"), why that is right, that "loaded_at can't decide it", and what `updated_at DESC` alone, `RANK` and a `MAX` join would do; but it never looks at the tied rows or notices that they disagree, so either choice loses a change. Question 2 (100%): "No ... SELECT DISTINCT * leaves 1,105 rows, and there are 1,073 update_ids", why the 32 survive, when it would be enough ("if every repeat came from the same run"), and how to find out (`GROUP BY update_id HAVING COUNT(*) > 1` and compare the rows). |

**Arithmetic.** 0.375 × 100 + 0.375 × 90 + 0.25 × 90 = 37.5 + 33.75 + 22.5 = 93.75%, which rounds to 9/10. That is
in the 9–10 band (duplicates defined by `update_id` with the reason, 1,073 rows; one row per customer with a stated
tie-breaker, 380 rows; checks run and read; both follow-ups answered with the numbers). Not a 10: the part 2 check is
a row count only, and the tied rows were never examined.

**Caps checked.**
- Answer key, "never says what makes two rows duplicates": not applied; part 1 says it in the first sentence.
- Answer key, "part 2 returns more than one row for some customers": not applied; 380 rows for 380 customers.
- SCORING.md main-trap cap (5): not applied; both traps (`DISTINCT *` at 1,105, and the same-second ties) were
  caught in the coding parts themselves.
- SCORING.md visibly-wrong-result cap (5): not applied; no result had more rows than entities.
- Fallback-recipe cap (8): not applicable; the session has no recipe part.
- Headline-claim cap (2): not applicable.

Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Part 2, the check.** Only `COUNT(*)` against `COUNT(DISTINCT customer_id)`. A descending sort missing would also
   pass that count; comparing with `MAX(updated_at)` or tracing customer 3001 would have caught it.
2. **Follow-up 1, the tied rows.** The rule is right and justified, but the 7 tied customers were never listed, so
   the fact that each pair disagrees (and one change is lost either way) went unnoticed.
3. Nothing else of substance.

The candidate's `selfReview` names the same two first ("my check was only the row count", "didn't look at what the
two tied rows actually say"), in the same order. Its third point, that part 1 "took almost 9 minutes", is true
(8:40 before part 2 was shown) but cost nothing: the session finished inside the time.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | nothing: every run worked first time |
| `dedup/p2` | 3 | ran, 380 rows | nothing: every run worked first time |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)`, `LAG` and the filter in an outer query all ran without
an error.

## Time

20:20 of 21:00, no pauses, no overtime. Part 1 about 8:40, part 2 about 6:50, the follow-up about 4:50.
