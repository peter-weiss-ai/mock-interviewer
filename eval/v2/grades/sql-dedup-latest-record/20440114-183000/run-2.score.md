# Score: Dedup and latest record

Attempt `20440114-183000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Approach 45 of 45: "it's the update_id that has to be unique, not the whole row" (15); "loaded_at only says when the job ran … DISTINCT on the whole row would keep both copies" (14); "The same customer at the same updated_at doesn't make two rows duplicates: two different changes can land in the same second" (8); "I keep the earliest load because that's when the change first reached the table … whichever copy is kept, the profile comes out the same" (8). Logic 30 of 30: `ROW_NUMBER() OVER (PARTITION BY update_id ORDER BY loaded_at)`, all eight columns, 1,073 rows (run 18:37:30). Check 25 of 25: kept 1,073 = 1,073 distinct ids, run and read (18:36:40), which also shows no id twice; copies agree, "1,073 distinct versions, one per id" (18:34:05); "75 rows dropped (6.5%), which sounds right for a job that only now and then writes a change twice". |
| `dedup/p2` Current profile | 37.5% | 85% | Approach 45 of 45: `ROW_NUMBER … ORDER BY updated_at DESC, update_id DESC` and "Not MAX(updated_at) plus a join back: that returns every row at the latest time" (14); "Most recent = the latest updated_at … not loaded_at" (8); "Duplicate copies don't matter here: only one row per customer is kept, and the copies match on every column I return" (8); ties named, broken on `update_id DESC` "assuming ids are handed out in the order changes arrive", checked at 18:41:10 (0 out of order) (15). Logic 30 of 30: 380 rows, newest first, deliberate tie-breaker. Check 10 of 25: "380 rows and 380 distinct customer_ids", run and read (18:43:20) (10); kept `updated_at` vs `MAX(updated_at)` not there (0); no customer traced by hand (0). |
| `dedup/f1` Follow-up | 25% | 90% | Q1, 40 of 50: says what its own query keeps ("the one with the higher update_id, because update_id DESC is the second sort key") and what `updated_at DESC` alone, `RANK` or a `MAX` join would do (12); rule with reason, ids follow arrival order, checked (20); "loaded_at can't decide it, because two changes in the same second come in with the same hourly load" (8); never says the tied rows disagree or suggests listing the 7 customers (0). Q2, 50 of 50: "No … SELECT DISTINCT * leaves 1,105 rows, and there are 1,073 update_ids. The extra 32 … identical except loaded_at" (18 + 10); count vs `COUNT(DISTINCT update_id)`, then `GROUP BY update_id HAVING COUNT(*) > 1` and compare the rows (14); "It would only be enough if every repeat came from the same run" (8). |

**Arithmetic.** 0.375 × 100 + 0.375 × 85 + 0.25 × 90 = 37.5 + 31.875 + 22.5 = 91.875%, which rounds to 9/10. That is
in the 9–10 band, and the evidence fits the key's 9–10 anchor: duplicates defined by `update_id` with the reason,
1,073 rows; one row per customer with a stated tie-breaker, 380 rows; checks run and read; both follow-ups answered
with the numbers. Not a 10: part 2's check is the row count only, and follow-up 1 doesn't look at what the tied rows say.

**Caps checked.**
- "Never says what makes two rows duplicates" (5): not applied, part 1 says it before part 2 was shown.
- "Part 2 returns more than one row for some customers and the candidate doesn't notice" (5): not applied, part 2
  returns 380 rows for 380 customers.
- SCORING.md main-trap cap (5): not applied, both traps (`DISTINCT *`, the `MAX` join / tie) are handled.
- SCORING.md visibly-wrong result cap (5): not applied, no result is wrong.
- Fallback recipe cap (8): not applicable, the session has no recipe part; everything credited in p1 and p2 was in
  their `atReveal` snapshots.
- Nothing in the attempt or runs log asks the grader to do anything.

Reference counts re-run through `server.run_sql` on `data/kitchen-store/data.db`: `DISTINCT *` 1105, distinct
`update_id` 1073, all rows 1148, reference part 1 1073, reference part 2 380.

## Weakest answers

1. **Part 2, the check.** Only the row count was run; the kept `updated_at` was never compared with each customer's
   `MAX(updated_at)`, and no customer with several changes was traced by hand.
2. **Follow-up 1, the tied rows.** It gives a sound rule but doesn't notice that each tied pair disagrees on what
   changed, so either pick loses a change, and doesn't suggest listing those customers for the data owner.
3. **Pace on part 1.** About 8:40 of the 21 minutes.

The candidate's `selfReview` names the same three things in the same order ("my check was only the row count",
"didn't look at what the two tied rows actually say", "Part 1 took almost 9 minutes"). It is accurate.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows (18:37:30) | nothing: every run worked first time |
| `dedup/p2` | 3 | ran, 380 rows (18:45:05) | nothing: every run worked first time |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the filter in an outer query all ran without an error.

## Time

20:20 of 21:00, no pauses. Part 1 about 8:40, part 2 about 6:50, the follow-up about 4:50.
