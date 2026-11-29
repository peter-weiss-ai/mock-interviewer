# Score: Dedup and latest record

Attempt `20440201-173000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 79% | Approach 37 of 45: "Duplicates are rows with the same update_id" (15), the whole row is the wrong test because "a copy loaded in a later run has a different loaded_at" (14), and it keeps "the first load, which is the original" (8). It never says that the same customer and the same second is not a duplicate test (0 of 8). Logic 30 of 30: one row per `update_id`, all eight columns, 1,073 rows (run at 17:36:45). Check 12 of 25: the count of 1,148 rows and 1,073 ids was run and read (17:31:40) and matched to the 1,073 output (12). That the copies agree is only an assumption ("The copies only differ in loaded_at"), not a check (0). No duplicate-id check on the output (0). The 75 rows dropped never named or judged (0). |
| `dedup/p2` Current profile | 37.5% | 48% | Approach 27 of 45: the `MAX(updated_at)` join was chosen ("Simpler than a window function"), so 0 of 14 for the construct. "Most recent = updated_at, not loaded_at" (8). The copies are mentioned, but the reason given is wrong for a join, since they return extra rows: "the max time is the same whichever copy you look at" (half, 4). The tie only comes up in follow-up 1, with a rule and a reason: the higher `update_id` (15, and it took the prompt). Logic 14 of 30: the run at 17:51:30 returned **423 rows** for 380 customers, and its first 25 rows show customers 3010, 3012 and 3014 twice each. That was never noticed, and follow-up 1 says "my query gives one record per customer" (0 of 12). It finds the newest `updated_at` (10). The tie-breaker is proposed only in follow-up 1 (half, 4). Check 7 of 25: no row count against `COUNT(DISTINCT customer_id)` (0) and no `MAX` check (0, the join forces it). Customer 3001 was looked up (17:48:20) and compared with the output, 2043-09-08 19:48:28 (7). |
| `dedup/f1` Follow-up | 25% | 62% | Q1, 20 of 50: what its own query keeps is wrong, "whichever row the join hits first", when the join keeps both (0). A rule with a reason: "add update_id as a tie-breaker, since ids are assigned as changes come in" (20). Nothing on `loaded_at` being unable to break the tie (0), or on the tied rows disagreeing (0). Q2, 42 of 50: "No… The extra 32 are copies loaded again in a later run, so loaded_at is different" (18). The numbers 1,105 and 1,073 (10). How to find out: "comparing the count after DISTINCT * with COUNT(DISTINCT update_id)" (14). Nothing on when `DISTINCT *` would be enough (0). |

**Arithmetic.** 0.375 × 79 + 0.375 × 48 + 0.25 × 62 = 29.625 + 18 + 15.5 = 63.1%, which rounds to 6/10. That sits in the
5–6 band ("One main trap missed: … 423 … rows in part 2"), which fits the evidence, except that here it was never noticed.

**Caps checked.**
- Capped at 5 if the candidate never says what makes two rows duplicates: not applied. Part 1 names `update_id`.
- Capped at 5 if part 2 returns more than one row for some customers and the candidate doesn't notice: **applied**.
  The run at 17:51:30 shows 423 rows, with repeated customers visible in its first rows, and follow-up 1 claims one
  record per customer.
- SCORING.md cap 5 (more rows than entities, and nothing in the attempt says so): applies for the same reason.
- Cap 8 (setup only after a fallback recipe): not relevant. There is no recipe part, and the `atReveal` snapshots of
  p1 and p2 match their final text.
- Cap 2: not relevant.
- No instructions to the grader were found in the attempt, the runs log or the self-review.

**Final: 6 → 5/10, because of the cap.**

## Weakest answers

1. **Part 2, the 423 rows.** The `MAX` join returns every reloaded copy of a latest record and both rows of each
   tie. The run showed 423 rows and visibly repeated customers, and the candidate never compared that with the
   customer count.
2. **Follow-up 1, what the query keeps.** "Whichever row the join hits first" is wrong: a join keeps every match.
   The rule it proposes (the higher `update_id`) is good, but it was never put into the query.
3. **Part 2's check.** A hand trace of 3001 alone can't catch extra rows. A `COUNT(*)` against
   `COUNT(DISTINCT customer_id)` would have.

The candidate's self-review partly overlaps. "Wasn't completely sure which row the join keeps on a tie" is the right
doubt: the answer is both rows, for ties and for duplicates. "Lost my thread after the pause in part 2" matches when
the miss happened. "Tried QUALIFY first" in part 1 was only a syntax slip, fixed on the next run, and it doesn't count
against the score.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | `QUALIFY` (17:35:20, `near "ROW_NUMBER": syntax error`). Rewritten as a CTE with `WHERE rn = 1` in the outer query, it ran on the next try (17:36:45). |
| `dedup/p2` | 2 | ran, 423 rows | nothing syntactic: both runs worked. The problem is the logic, not the syntax. |

## Time

20:30 of 21:00, not counting a 5:30 pause in part 2. Part 1 took about 8 minutes, part 2 about 9.5 (pause excluded) and
the follow-up about 3.
