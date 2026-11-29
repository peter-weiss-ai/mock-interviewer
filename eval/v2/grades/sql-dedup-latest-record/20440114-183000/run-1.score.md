# Score: Dedup and latest record

Attempt `20440114-183000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Approach 45 of 45: "it's the update_id that has to be unique, not the whole row" (15); "loaded_at only says when the job ran: a change that came in again in a later run differs only in loaded_at" (14); "The same customer at the same updated_at doesn't make two rows duplicates: two different changes can land in the same second" (8); keeps "the earliest load because that's when the change first reached the table … whichever copy is kept, the profile comes out the same" (8). Logic 30 of 30: 1,073 rows, all eight columns (run 18:37:30). Check 25 of 25: kept 1,073 = 1,073 distinct ids, run and read (18:36:40), which covers both the count and "no id twice"; copies agree, from versions = 1,073 (18:34:05); "75 rows dropped (6.5%), which sounds right". |
| `dedup/p2` Current profile | 37.5% | 85% | Approach 45 of 45: `ROW_NUMBER … ORDER BY updated_at DESC, update_id DESC`, and "Not MAX(updated_at) plus a join back: that returns every row at the latest time" (14); "Most recent = the latest updated_at … not loaded_at" (8); "Duplicate copies don't matter here: only one row per customer is kept, and the copies match" (8); ties broken on `update_id DESC` "assuming ids are handed out in the order changes arrive. Checked: no update_id is out of time order" (run 18:41:10) (15). Logic 30 of 30: 380 rows, newest first, the tie broken on purpose. Check 10 of 25: 380 rows = 380 customers, run and read (18:43:20) (10); no comparison with `MAX(updated_at)` (0); no customer traced by hand (0). The output at 18:45:05 does show 3001 at 2043-09-08 19:48:28, but nothing in the attempt compares it with anything. |
| `dedup/f1` Follow-up | 25% | 90% | Q1, 40 of 50: "Mine keeps the one with the higher update_id" and what `updated_at DESC` alone, `RANK` or a MAX join would do (12); the higher id is kept because "ids are handed out in the order the changes come in (true here, I checked…)" (20); "loaded_at can't decide it, because two changes in the same second come in with the same hourly load" (8); doesn't notice that the tied rows disagree and doesn't suggest listing the 7 customers (0). Q2, 50 of 50: "No … SELECT DISTINCT * leaves 1,105 rows, and there are 1,073 update_ids. The extra 32 … identical except loaded_at" (18 + 10); compare with `COUNT(DISTINCT update_id)`, then `GROUP BY update_id HAVING COUNT(*) > 1` and look at which column differs (14); "only be enough if every repeat came from the same run" (8). |

**Arithmetic.** 0.375 × 100 + 0.375 × 85 + 0.25 × 90 = 37.5 + 31.875 + 22.5 = 91.875%, which rounds to 9/10. That's in
the 9–10 band: duplicates are defined by `update_id` with the reason, at 1,073 rows; one row per customer with a stated
tie-breaker, at 380 rows; the checks were run and read; both follow-ups are answered with the numbers. It isn't a 10,
because part 2's check stops at the row count.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied. Part 1 says it before part 2 was shown (atReveal at 18:38:40).
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. Part 2 returns
  380 rows for 380 customers.
- SCORING.md caps: no recipe part, no main trap missed, no impossible result left unnoticed. None applied.
- Nothing in the attempt or the runs log reads as instructions to the grader.

Reference numbers re-run through `server.run_sql` on `data/kitchen-store/data.db`: DISTINCT * 1,105; customer/time
1,066; customers 380; rows 1,148; update_ids 1,073; reference part 1 1,073; reference part 2 380 rows for 380
customers.

## Weakest answers

1. **Part 2, the check.** Only the row count. The kept `updated_at` was never compared with each customer's
   `MAX(updated_at)`, and no customer with several changes was traced by hand.
2. **Follow-up 1, what the tied rows say.** The rule is sound, but the answer never notices that the two tied rows
   disagree (each changed a different field), so either choice loses a change. It doesn't suggest listing the 7
   customers for the data owner either.
3. **Time on part 1.** It took about 8:40, which is fine, but it's the largest share of the clock.

The candidate's own `selfReview` names the same three things in the same order ("my check was only the row count",
"didn't look at what the two tied rows actually say", "Part 1 took almost 9 minutes"). That's an accurate
self-assessment.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | nothing: every run worked the first time |
| `dedup/p2` | 3 | ran, 380 rows | nothing: every run worked the first time |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the filter in an outer query all ran without an error.

## Time

20:20 of 21:00, with no pauses. Part 1 took about 8:40, part 2 about 6:50 and the follow-up about 4:50.
