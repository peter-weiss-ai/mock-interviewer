# Score: Dedup and latest record

Attempt `20440119-071000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 6% | Approach 0 of 45: "GROUP BY to remove the duplicates." It never says what makes two rows duplicates, says nothing about `loaded_at`, the same-second case or which copy survives, and the assumptions box is empty. Logic 6 of 30: `SELECT * FROM profile_updates GROUP BY customer_id` returned 380 rows (run at 07:13:40), one per customer, which is part 2's question and not 1,073. All eight columns are there (6 of 6), but the row count gets 0 of 24. Check 0 of 25: "Ran it, no errors." That is not a check, and the 380 rows were never compared with anything. |
| `dedup/p2` Current profile | 37.5% | 20% | Approach 8 of 45: "MAX(updated_at) is the most recent change" names the right column (8 of 8). But the construct is `GROUP BY` with "MAX on those" other columns, not `ROW_NUMBER`. It says nothing about part 1's copies, and there is no tie in the part. Logic 12 of 30: 380 rows, one per customer (12 of 12). But `MAX(email)`, `MAX(city)` and `MAX(newsletter)` are each taken on their own, so the row returned is not any real record. My own check found 201 of 380 customers whose email, city or newsletter differs from their latest record, and the candidate's own run shows customer 3004 in "Sydney". So "the latest record" gets 0 of 10, and "the tie broken on purpose" gets 0 of 8. Check 0 of 25: the box is empty. |
| `dedup/f1` Follow-up | 25% | 15% | Q1, 6 of 50: "MAX would just take the bigger one" describes its own query loosely (half of 12). "It doesn't really matter which one" is no rule (0 of 20). Nothing on `loaded_at` and nothing on the rows disagreeing. Q2, 9 of 50: "No, I'd use GROUP BY like in part 1" says no, but the reason given is speed ("DISTINCT * can be slow"), not what `DISTINCT` misses (half of 18). There are no numbers, no test and nothing on when it would be enough. |

**Arithmetic.** 0.375 × 6 + 0.375 × 20 + 0.25 × 15 = 2.25 + 7.5 + 3.75 = 13.5%. That rounds to 1/10, the minimum. It
lands in the 1–2 band, "no working idea of either part," which fits the evidence: part 1 collapses to one row per
customer, and part 2 builds a profile from several rows mixed together. No move between bands.

**Caps checked.**
- "Never says what makes two rows duplicates": applies. Part 1 and the follow-up never say it. The cap is 5, and the
  score is already below it.
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": does not apply. Part 2
  returns 380 rows. Its fault is a different one: the columns are mixed across rows.
- SCORING.md main-trap cap (5): applies. `DISTINCT *` and the tie are never recognized, but the score is already
  below the cap.
- Nothing in the attempt tried to give the grader instructions.

## Weakest answers

1. **Part 1 has no definition of a duplicate.** `GROUP BY customer_id` throws away 768 real updates (1,148 rows in,
   380 out), and "Ran it, no errors" was taken as the check.
2. **Part 2 has per-column `MAX`.** Each column's maximum comes from a different row, so the email and city are the
   alphabetically largest ones, not the latest ones.
3. **Follow-up 1: "It doesn't really matter."** The tied rows disagree, so it does matter, and no rule was given.

The candidate's own note says "Not sure about the follow-up answers", "Part 2 might be slow on a big table" and
"Should have written more in the boxes". The first and third are fair. The second misses the real problem: part 2
isn't slow, it's wrong. Neither the note nor the attempt sees that part 1 returned one row per customer.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 1 | ran, 380 rows | nothing. It ran first time only because SQLite accepts `SELECT *` with `GROUP BY`, which most engines reject. |
| `dedup/p2` | 1 | ran, 380 rows | nothing: it ran first time |

`WITH`, `ROW_NUMBER() OVER (...)` and filtering on a window result in an outer query were never tried, so this
attempt shows nothing about them.
