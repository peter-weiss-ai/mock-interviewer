# Score: Dedup and latest record

Attempt `20440114-183000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 100% | Approach 45 of 45: "it's the update_id that has to be unique, not the whole row. loaded_at only says when the job ran", keeps the earliest load "because that's when the change first reached the table", and "The same customer at the same updated_at doesn't make two rows duplicates". Logic 30 of 30: `ROW_NUMBER() OVER (PARTITION BY update_id ORDER BY loaded_at)`, `rn = 1`, all eight columns, 1,073 rows (18:37:30). Check 25 of 25: these were run and read. 1,148 rows and 1,073 ids (18:31:50). 1,105 for `DISTINCT *`, 1,073 versions, 1,066 customer/time pairs (18:34:05). 1,073 kept with 1,073 distinct ids (18:36:40). "75 rows dropped (6.5%)" was judged plausible. |
| `dedup/p2` Current profile | 37.5% | 90% | Approach 45 of 45: `ROW_NUMBER` with `updated_at DESC, update_id DESC`. Rules out the MAX join and `RANK() = 1` because both "would come back" with duplicate and tied rows. "Most recent = the latest updated_at … not loaded_at". "Duplicate copies don't matter here". Ties broken on `update_id DESC` "assuming ids are handed out in the order changes arrive", checked at 18:41:10 (0 out of order), with a plan to confirm with the people who run the source systems. Logic 30 of 30: 380 rows, one per customer, with the tie broken on purpose (18:45:05). Check 15 of 25: "380 rows and 380 distinct customer_ids" was run and read (18:43:20). Nothing compares the kept `updated_at` with `MAX(updated_at)`, and no customer was traced by hand. |
| `dedup/f1` Follow-up | 25% | 90% | Q1 is strong. It says what its own query keeps ("the higher update_id, because update_id DESC is the second sort key") and why that row is the right one. It says "loaded_at can't decide it" because both rows arrive in the same hourly load, and what `ROW_NUMBER` alone, `RANK` or a MAX join would do. It never notices that the tied rows disagree, so either choice loses a change, and it doesn't suggest listing the 7 customers for the data owner. Q2 is full marks: "No… SELECT DISTINCT * leaves 1,105 rows, and there are 1,073 update_ids". It says when `DISTINCT *` would be enough and how to find out (`GROUP BY update_id HAVING COUNT(*) > 1`, then the rows side by side). |

**Arithmetic.** 0.375 × 100 + 0.375 × 90 + 0.25 × 90 = 37.5 + 33.75 + 22.5 = 93.75%, which rounds to 9/10. That is in the
9–10 band, and the evidence fits the key's 9–10 anchor: duplicates defined by `update_id` with the reason, 1,073 rows;
one row per customer with a stated tie-breaker, 380 rows; checks run and read; both follow-ups answered with the
numbers. It is not a 10, because the part 2 check was only a row count and the tied rows' contents were never examined.

**Caps checked.**
- "Never says what makes two rows duplicates" (cap 5): not applied. Part 1 says the same `update_id`.
- "Part 2 returns more than one row for some customers and the candidate doesn't notice" (cap 5): not applied. Part 2
  returns 380 rows for 380 customers.
- SCORING.md main trap missed (cap 5): not applied. The `DISTINCT *` trap was caught in part 1 (18:34:05).
- Result visibly wrong and unremarked (cap 5): not applied.
- Setup only after a fallback part (cap 8): not applied. The session has no recipe part, and every part's text was
  written before the next part was shown (the `atReveal` snapshots match the final text).
- Headline claim accepted (cap 2): not applicable.

The attempt and the runs log contained no instructions addressed to the grader.

**Grader's note.** Shell access was denied in this grading run, so I could not re-run the reference answers through
`server.run_sql`. The reference numbers used here (1,073, 1,105, 1,066, 380, 0 ids out of order) come from the answer
key's recorded outputs, which `tests/test_reference_answers.py` checks. Every number the candidate is credited with
also appears in their own runs log.

## Weakest answers

1. **Part 2, the check.** The only check was the row count. The kept `updated_at` was never compared with each
   customer's `MAX(updated_at)`, and no customer was traced by hand (for example 3001, whose row at 18:45:05 shows
   2043-09-08 19:48:28 and not the signup row).
2. **Follow-up 1, what the tied rows say.** The rule and its reason are right, but the candidate never looked at the 7
   tied pairs. Each pair changes different fields from the same starting profile, so keeping either row loses a change.
3. **Time on part 1.** About 8 min 40 s of the 21 minutes.

These match the candidate's own `selfReview`, in the same order: "my check was only the row count", "didn't look at
what the two tied rows actually say", "Part 1 took almost 9 minutes". The self-assessment is accurate. The time on
part 1 cost nothing in the score: the session finished within the 21 minutes with no overtime.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | nothing: every run worked first time |
| `dedup/p2` | 3 | ran, 380 rows | nothing: every run worked first time |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the `rn = 1` filter in an outer query all ran with no
error, and so did `LAG` in a subquery.

## Time

20:20 of 21:00, no pauses and no overtime. Part 1 took about 8 min 40 s, part 2 about 6 min 50 s, and the follow-up
about 4 min 50 s.
