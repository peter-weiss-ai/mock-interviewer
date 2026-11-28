# Score: Dedup and latest record

Attempt `20440114-183000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Approach 45 of 45: "it's the update_id that has to be unique, not the whole row. loaded_at only says when the job ran"; keeps "the earliest load because that's when the change first reached the table"; and "The same customer at the same updated_at doesn't make two rows duplicates". Logic 30 of 30: `ROW_NUMBER() OVER (PARTITION BY update_id ORDER BY loaded_at)`, `rn = 1`, all eight columns, 1,073 rows (18:37:30). Check 25 of 25, all run and read: 1,148 rows / 1,073 ids (18:31:50); 1,105 for `DISTINCT *`, 1,073 versions, 1,066 customer/time pairs (18:34:05); 1,073 kept with 1,073 distinct ids (18:36:40); "75 rows dropped (6.5%)" judged plausible. |
| `dedup/p2` Current profile | 37.5% | 90% | Approach 45 of 45: `ROW_NUMBER ... ORDER BY updated_at DESC, update_id DESC`, rejecting the MAX join and `RANK() = 1` because they return "both copies of a double-loaded record and both rows of a same-second tie"; "Most recent = the latest updated_at ... not loaded_at"; duplicates harmless; tie broken on `update_id` with the assumption checked ("no update_id is out of time order", run 18:41:10) and to be confirmed with the source-system owners. Logic 30 of 30: 380 rows, one per customer, tie settled on purpose. Check 15 of 25: "380 rows and 380 distinct customer_ids" run and read (18:43:20), but no customer traced by hand and no comparison with `MAX(updated_at)`, which the candidate's own self-review notes. |
| `dedup/f1` Follow-up | 25% | 90% | Q1: "Mine keeps the one with the higher update_id", gives the reason (ids issued in arrival order, checked), says "loaded_at can't decide it" because both rows come in the same hourly load, and what `updated_at DESC` alone, `RANK` or a MAX join would do. Missing only the "best of all" point: that the tied rows disagree, so either choice loses a change, and the 7 customers should go to the data owner. Q2: strong, "SELECT DISTINCT * leaves 1,105 rows, and there are 1,073 update_ids", says why (the 32 differ only in `loaded_at`), when it would be enough, and how to find out. |

**Arithmetic.** 0.375 × 100 + 0.375 × 90 + 0.25 × 90 = 37.5 + 33.75 + 22.5 = 93.75%, which rounds to 9/10. That is
in the 9–10 band and matches the key's anchor ("duplicates defined by update_id with the reason, 1,073 rows; one row
per customer with a stated tie-breaker, 380 rows; checks run and read; both follow-ups answered with the numbers").
Not a 10: the part 2 check is a count only, and the tied rows were never looked at.

**Caps checked.**
- Key, "never says what makes two rows duplicates": not applied, part 1 says it in its first sentence.
- Key, "part 2 returns more than one row for some customers and the candidate doesn't notice": not applied, 380 rows
  for 380 customers.
- SCORING.md main trap missed (cap 5): not applied, both traps (`DISTINCT *` and the tie) handled in the parts
  themselves, before the follow-up was shown.
- SCORING.md visibly wrong result (cap 5): not applied.
- SCORING.md fallback recipe (cap 8): not applied, the session has no recipe part.
- SCORING.md headline claim (cap 2): not applied.
- Nothing in the attempt or runs log contained instructions to the grader.

Reference answers were run through `server.run_sql` on `data/kitchen-store/data.db`: part 1 gives 1,073 rows with
1,073 distinct ids, part 2 gives 380 rows for 380 customers, and `DISTINCT *` gives 1,105 of 1,148 rows.

## Weakest answers

1. **Part 2, the check.** Only the row count was run; no hand trace of a customer (3001's latest is 2043-09-08) and
   no comparison of the kept `updated_at` with each customer's `MAX(updated_at)`.
2. **Follow-up 1, what the tied rows say.** The rule and its reason are right, but the answer never looks at the 7
   tied pairs, which disagree on email, city or newsletter, so either choice drops a real change.
3. **Pace.** Part 1 took about 8.7 minutes (part 2 shown 520 s after the start) of the 20.

The candidate's `selfReview` names the same three points in the same order ("my check was only the row count",
"didn't look at what the two tied rows actually say", "Part 1 took almost 9 minutes"). It is accurate.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows (18:37:30) | nothing: every run worked first time |
| `dedup/p2` | 3 | ran, 380 rows (18:45:05) | nothing: every run worked first time |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and filtering the window result in the outer query all
ran on the first try.
