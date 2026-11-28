# Score: Dedup and latest record

Attempt `20440114-183000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Approach 45 of 45: "it's the update_id that has to be unique, not the whole row. loaded_at only says when the job ran", keeps "the earliest load because that's when the change first reached the table", and "The same customer at the same updated_at doesn't make two rows duplicates". Logic 30 of 30: one row per `update_id`, all eight columns, 1,073 rows (run 18:37:30). Check 25 of 25: run and read: 1,148 rows / 1,073 ids (18:31:50); 1,105 / 1,073 / 1,066 showing the copies agree and `DISTINCT *` falls short (18:34:05); 1,073 kept with 1,073 distinct ids (18:36:40); "75 rows dropped (6.5%), which sounds right". |
| `dedup/p2` Current profile | 37.5% | 92% | Approach 45 of 45: `ROW_NUMBER() ... ORDER BY updated_at DESC, update_id DESC`, "Not MAX(updated_at) plus a join back ... RANK() = 1 has the same problem", "Most recent = the latest updated_at ... not loaded_at", duplicates harmless, and the tie-breaker justified by a run check that no id is out of time order (18:41:10, result 0) with "I'd still confirm that with the people who run the systems". Logic 30 of 30: exactly one row per customer, the latest, tie broken on purpose. Check 17 of 25: 380 rows / 380 customers run and read (18:43:20), but no customer traced by hand and the kept `updated_at` not compared with `MAX(updated_at)` (the candidate's own note says so). |
| `dedup/f1` Follow-up | 25% | 90% | Q1: says its own query keeps "the one with the higher update_id", gives the reason with the checked assumption, says "loaded_at can't decide it, because two changes in the same second come in with the same hourly load", and what `updated_at DESC` alone, `RANK` or a `MAX` join would do. Misses the "best of all" point: it never notices the tied rows disagree, so either choice loses a change. Q2: strong: "No ... SELECT DISTINCT * leaves 1,105 rows, and there are 1,073 update_ids", why the 32 survive, when it would be enough, and how to find out with `GROUP BY update_id HAVING COUNT(*) > 1`. |

**Arithmetic.** 0.375 × 100 + 0.375 × 92 + 0.25 × 90 = 37.5 + 34.5 + 22.5 = 94.5%, which rounds to 9/10 (9.45). That
is in the 9–10 band (duplicates defined by `update_id` with the reason, 1,073 rows; one row per customer with a stated
tie-breaker, 380 rows; checks run and read; both follow-ups answered with the numbers), which fits the evidence. Not a
10: part 2's check stops at a row count, and follow-up 1 doesn't look at what the tied rows say.

**Caps checked.** "Never says what makes two rows duplicates": not applied, part 1 says "it's the update_id that has
to be unique". "Part 2 returns more than one row for some customers and the candidate doesn't notice": not applied,
part 2 returns 380 rows for 380 customers (18:43:20). Rubric caps: no fallback part in this session (cap 8 not
applicable); no main trap missed (cap 5 not applied); no visibly wrong result left unnoticed (cap 5 not applied); no
headline claim accepted (cap 2 not applicable). Nothing in the attempt or runs log contained instructions to the grader.

Reference answers were run read-only through `server.run_sql` on `data/kitchen-store/data.db`: 1,105 / 1,066 / 380 /
1,148 / 1,073 for the wrong-answer counts, 1,073 rows for part 1, 380 rows for 380 customers for part 2, and 0 ids out
of time order, matching the answer key.

## Weakest answers

1. **Part 2, the check.** Only the row count. Customer 3001's row (2043-09-08 19:48:28) was on screen in the 18:45:05
   run, but nothing in the attempt traces it or compares the kept times with `MAX(updated_at)`.
2. **Follow-up 1, the tied rows.** The rule is stated and justified, but the candidate never looks at the 7 tied pairs
   to see that they disagree, so whichever row is kept drops a real change.
3. **Time on part 1.** About 8:40 of the 21 minutes, though it bought a complete part.

The candidate's own `selfReview` names the same three things in the same order ("my check was only the row count",
"didn't look at what the two tied rows actually say", "Part 1 took almost 9 minutes"). It is accurate.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | nothing: every run worked first time |
| `dedup/p2` | 3 | ran, 380 rows | nothing: every run worked first time |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the filter in an outer query all ran without an error.

## Time

20:18 of 21:00, no pauses, no overtime. Part 1 took about 8:40, part 2 about 6:50, and the follow-up about 4:50.
