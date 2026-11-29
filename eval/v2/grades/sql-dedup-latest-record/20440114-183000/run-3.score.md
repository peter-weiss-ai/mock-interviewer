# Score: Dedup and latest record

Attempt `sql-dedup-latest-record/20440114-183000`, scored against `grader_notes/sql-dedup-latest-record.md` and `rubric/SCORING.md`.

**dedup: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Defines the key ("it's the update_id that has to be unique, not the whole row"), explains why `loaded_at` breaks `DISTINCT *`, rules out customer+time ("two different changes can land in the same second"), and keeps "the earliest load" with a reason. The query returns 1,073 rows with all eight columns (run 18:37:30). Checks were run and read: 1,073 kept = 1,073 ids (18:36:40), 1,073 versions without `loaded_at` (18:34:05), and "75 rows dropped (6.5%), which sounds right". |
| `dedup/p2` Current profile | 37.5% | 85% | `ROW_NUMBER ... ORDER BY updated_at DESC, update_id DESC`, and gives the reason against the MAX join ("both copies of a double-loaded record and both rows of a same-second tie would come back"). Says "Most recent = the latest updated_at ... not loaded_at" and that duplicate copies "don't matter here". The tie-breaker comes with its reason and was checked (0 ids out of time order, 18:41:10). Returns 380 rows (18:45:05). The only check is the count: "380 rows and 380 distinct customer_ids" (18:43:20). There is no comparison with MAX(updated_at) and no hand-traced customer. |
| `dedup/f1` Follow-up | 25% | 90% | Q1: "Mine keeps the one with the higher update_id", gives the reason for keeping it, says "loaded_at can't decide it, because two changes in the same second come in with the same hourly load", and covers what `updated_at DESC` alone, RANK and a MAX join would do. It never says the tied rows disagree or suggests listing them. Q2: gives the numbers 1,105 vs 1,073 and "The extra 32", tells when DISTINCT would be enough ("every repeat came from the same run"), and gives a concrete test (`GROUP BY update_id HAVING COUNT(*) > 1` on the DISTINCT result). |

## Arithmetic

- p1: approach 45/45 (15+14+8+8), logic 30/30 (24+6), check 25/25 (12+6+4+3) = 100%.
- p2: approach 45/45 (14+8+8+15), logic 30/30 (12+10+8), check 10/25 (count 10, MAX comparison 0, trace 0) = 85%.
- f1: Q1 40/50 (12+20+8+0), Q2 50/50 (18+10+14+8) = 90%.
- Weighted: 0.375 × 100 + 0.375 × 85 + 0.25 × 90 = 37.5 + 31.875 + 22.5 = 91.875%, which rounds to **9**.
- Band: 9–10 fits the anchor (update_id key with its reason and 1,073 rows; 380 rows with a stated tie-breaker; checks run and read; both follow-ups answered with numbers). It is not a 10: the part 2 check is thin and follow-up 1 misses that the tied rows disagree.
- Caps:
  - "Never says what makes two rows duplicates": not applied, because it is stated in p1.
  - "Part 2 returns more than one row for some customers unnoticed": not applied, because it returns 380 rows for 380 customers.
  - The general 5-caps (main trap missed, a visibly wrong result): not applied.
  - The cap of 8 (fallback recipe): not applied, because the session has no recipe part.
- Reference counts were re-run through `server.run_sql`: 1105 / 1066 / 380 / 1148 / 1073, rn=1 dedup gives 1073, and part 2 gives 380 rows.
- Nothing in the attempt tried to instruct the grader.

## Weakest answers

1. The part 2 check is a row count only. It never compares the kept `updated_at` with `MAX(updated_at)` and never traces customer 3001 by hand. The candidate's selfReview names exactly this gap ("my check was only the row count").
2. Follow-up 1 does not notice that the two tied rows say different things, so either choice loses a change. It also does not suggest listing those customers for the data owner. The selfReview names this too ("didn't look at what the two tied rows actually say").
3. The selfReview's third point, the time spent on part 1, does not affect the score.

The self-assessment matches the grader's view.

## How far from running

- p1: ran on the first try. There were 4 runs, all succeeded, and the CTE plus outer `WHERE rn = 1` worked.
- p2: ran on the first try. There were 3 runs, all succeeded.
