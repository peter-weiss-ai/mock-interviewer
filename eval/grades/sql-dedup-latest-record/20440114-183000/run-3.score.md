# Score: Dedup and latest record

Attempt `20440114-183000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Approach 45 of 45: "it's the update_id that has to be unique, not the whole row. loaded_at only says when the job ran", keeps the earliest load with a reason, and says "The same customer at the same updated_at doesn't make two rows duplicates". Logic 30 of 30: `ROW_NUMBER() OVER (PARTITION BY update_id ORDER BY loaded_at)`, `rn = 1`, all eight columns, 1,073 rows (18:37:30). Check 25 of 25: run and read: 1,148 rows / 1,073 ids (18:31:50), 1,105 for `DISTINCT *`, 1,073 versions without `loaded_at` so the copies agree, 1,066 customer/time pairs (18:34:05), and kept 1,073 = 1,073 distinct ids (18:36:40). |
| `dedup/p2` Current profile | 37.5% | 90% | Approach 45 of 45: `ROW_NUMBER` with `updated_at DESC, update_id DESC`, and why not "MAX(updated_at) plus a join back" or "RANK() = 1"; "Most recent = the latest updated_at ... not loaded_at"; duplicates harmless; ties named as real, tie-breaker assumption checked (0 ids out of time order, 18:41:10) and flagged to confirm with the source owners. Logic 30 of 30: 380 rows, one per customer, tie broken on purpose (18:45:05). Check 15 of 25: "380 rows and 380 distinct customer_ids" run and read (18:43:20); no customer traced by hand and no comparison with `MAX(updated_at)`. |
| `dedup/f1` Follow-up | 25% | 92% | Q1: "Mine keeps the one with the higher update_id", says why it should, says "loaded_at can't decide it" because tied changes share the hourly load, and what `updated_at DESC` alone, `RANK` or a `MAX` join would do. Misses that the tied rows disagree, so either choice loses a change, and doesn't suggest listing the 7 customers. Q2: strong: "SELECT DISTINCT * leaves 1,105 rows, and there are 1,073 update_ids", the 32 reloads, when it would be enough, and how to find out with `GROUP BY update_id HAVING COUNT(*) > 1`. |

**Arithmetic.** 0.375 × 100 + 0.375 × 90 + 0.25 × 92 = 37.5 + 33.75 + 23 = 94.25%, which rounds to 9/10. That is in
the 9–10 band (duplicates by `update_id` with the reason, 1,073 rows; one row per customer with a stated tie-breaker,
380 rows; checks run and read; both follow-ups answered with the numbers), which fits the evidence. Not a 10: the
part 2 check is a row count only, and the follow-up doesn't look at what the tied rows say.

**Caps checked.**
- "Never says what makes two rows duplicates" (cap 5): not applied, part 1 says the same `update_id`.
- "Part 2 returns more than one row for some customers and the candidate doesn't notice" (cap 5): not applied, part 2
  returns 380 rows for 380 customers.
- SCORING.md main-trap cap (5): not applied, both traps (`DISTINCT *`, the tie) were caught in the coding parts.
- SCORING.md visibly-wrong-result cap (5): not applied.
- Fallback-recipe cap (8): not applicable, the session has no recipe part. All part 2 runs (18:41:10–18:45:05)
  came before the follow-up was shown (18:45:30).
- Nothing in the attempt or runs log asked the grader to do anything.

Reference answers were run through `server.run_sql` on `data/kitchen-store/data.db` before scoring: 1,105 / 1,066 /
380 / 1,148 / 1,073 for the wrong-answer counts, 1,073 rows for part 1, 380 for part 2, 0 ids out of time order.

## Weakest answers

1. **Part 2, the check.** Only `COUNT(*)` against `COUNT(DISTINCT customer_id)`. The run at 18:45:05 shows customer
   3001 at 2043-09-08 19:48:28, but the attempt never traces it or compares with `MAX(updated_at)`.
2. **Follow-up 1, the tied rows' content.** The rule and reason are right, but the answer doesn't notice that the two
   rows of each tie change different fields, so either choice drops a real change.
3. **Time on part 1.** 8:40 of the 21 minutes, though every minute went into checks that paid off later.

The candidate's own note names the same three things in the same order ("my check was only the row count", "didn't
look at what the two tied rows actually say", "Part 1 took almost 9 minutes"). The self-review is accurate.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | nothing: every run worked first time |
| `dedup/p2` | 3 | ran, 380 rows | nothing: every run worked first time |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the filter in an outer query all ran without an error.

## Time

20:20 of 21:00, no pauses. Part 1 about 8:40, part 2 about 6:50, the follow-up about 4:50.
