# Score: Dedup and latest record

Attempt `20431212-193000`, a made-up candidate's sample attempt · answer key
[`grader_notes/sql-dedup-latest-record.md`](../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../rubric/SCORING.md)

**Score: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 80% | Approach 35 of 45: defines a duplicate as "the same change loaded more than once, so the same update_id" and says why a window function, but the written assumption "the copies of a change are identical" is wrong for 32 updates, and it never says why the first copy is the one to keep. Logic 30 of 30: 1,073 rows. Check 15 of 25: the count was run and read (19:32:40, 19:37:20), and `SELECT DISTINCT *` was caught at 1,105 rows (19:34:10), but nothing checks that the copies agree. |
| `dedup/p2` Current profile | 37.5% | 65% | Approach 25 of 45: `ROW_NUMBER` chosen for the right reason ("MAX(updated_at) per customer joined back gave 423 rows for 380 customers"), and "most recent means the latest updated_at" is stated, but there is no tie-breaker and the part never mentions ties. Logic 25 of 30: one row per customer, the latest, with the 7 tied customers left to chance. Check 15 of 25: `COUNT(DISTINCT customer_id)` run and matched (19:42:15); no customer traced by hand. |
| `dedup/f1` Follow-up | 25% | 75% | Question 1: says its own query picks "one of them and which one is up to the database", and chooses `update_id DESC` with the assumption and a plan to confirm it; but offers `loaded_at` as a fallback, which can't break these ties, and doesn't notice that the tied rows disagree. Question 2: strong, with the 1,105 and 1,073 it had run, and how to find out. |

**Arithmetic.** 0.375 × 80 + 0.375 × 65 + 0.25 × 75 = 30 + 24.375 + 18.75 = 73.1%, which rounds to 7/10. That is in
the 7–8 band (the right approach and a clear answer, with one real gap: the tie), which fits the evidence.

**Caps checked.** "Never says what makes two rows duplicates": not applied, part 1 says it. "Part 2 returns more than
one row for some customers and the candidate doesn't notice": not applied, the 423 rows were noticed and fixed.

## Weakest answers

1. **Part 2, the tie.** The query keeps one row per customer but not a chosen one for customers 3076, 3159, 3233,
   3283, 3307, 3320 and 3376. Only the follow-up brought a tie-breaker out.
2. **Part 1, the stated assumption.** "The copies of a change are identical" is not true for the 32 updates loaded
   again an hour later. The query is right anyway, because it keys on `update_id`.
3. **Follow-up 1, `loaded_at` as a fallback.** Both rows of every tied pair came in the same load.

The candidate's own note names the same three things in a different order ("went to MAX plus a join first", "never
said what happens on a tie", "should have looked at what differs between the copies"). The first is less of a
problem than it felt: the count caught it within two minutes.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 4 | ran, 1,073 rows | nothing: every run worked first time |
| `dedup/p2` | 3 | ran, 380 rows | nothing: every run worked first time |

Close to running: `WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the filter in an outer query all
ran without an error. The SQL notes box was not needed.

## Time

20:40 of 21:00. The first part took about 8.5 minutes, the second about 7, and the follow-up about 5.
