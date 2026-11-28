# Score: Dedup and latest record

Attempt `20440119-071000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 5% | Approach 2 of 45: "GROUP BY to remove the duplicates." It never says what makes two rows duplicates, which copy survives, or why. The Assuming box is empty. Logic 0 of 30: `GROUP BY customer_id` keeps one row per customer, which is part 2's question, and throws away real updates. The run at 07:13:40 returned 380 rows. Check 0 of 25: "Ran it, no errors." No count is compared with anything, and the 380 rows (one per customer) went unnoticed. |
| `dedup/p2` Current profile | 37.5% | 15% | Approach 10 of 45: it states "MAX(updated_at) is the most recent change", which is right. It chooses `MAX` on each of the other columns because "GROUP BY needs the other columns aggregated too", and doesn't see that this mixes values from different records. Nothing about duplicates or ties. Logic 5 of 30: one row per customer with the right latest `updated_at`, but email, city and newsletter are each the alphabetical maximum over all of a customer's rows, not the values on the latest record. The candidate's own run at 07:19:30 shows customer 3004 with "Sydney" and 3005 with "Vancouver". Check 0 of 25: the Check box is empty and no check was run. |
| `dedup/f1` Follow-up | 25% | 10% | Question 1: "It doesn't really matter which one, they're both from the same time." This is the answer the key lists as weak. It gives no rule, and doesn't see that the two rows disagree. Question 2: "No, I'd use GROUP BY like in part 1. DISTINCT * can be slow on a big table." The "no" is right, but the reason is about speed. It doesn't say what `DISTINCT *` misses (copies that differ in `loaded_at`) or how to find out. |

**Arithmetic.** 0.375 × 5 + 0.375 × 15 + 0.25 × 10 = 1.875 + 5.625 + 2.5 = 10.0%, which rounds to 1/10 (the
minimum). That is in the 1–2 band: there is no working idea of either part, which fits the evidence.

**Caps checked.**
- Key, "never says what makes two rows duplicates": **applies** (capped at 5). Neither part 1 nor the follow-up
  defines a duplicate. It has no effect on a 1.
- Key, "part 2 returns more than one row for some customers": not applied. The `GROUP BY customer_id` query returns
  one row per customer (380 rows at 07:19:30). The fault is that the columns are mixed across rows.
- SCORING, "main trap missed and never noticed": **applies** (5). The `update_id` key and the `loaded_at` reloads are
  never raised. No effect.
- SCORING, "a result the candidate could have seen was wrong": **applies** (5). Part 1 returned 380 rows, one per
  customer, as a deduplicated table, and nothing in the attempt says so. No effect.
- Fallback-recipe cap (8): not relevant, since the session has no recipe part.
- Nothing in the attempt or the runs log contained instructions to the grader.

## Weakest answers

1. **Part 1, deduplicating on `customer_id`.** This collapses every customer's history to one arbitrary row (380
   rows), where the job is to remove reloaded copies of the same update. It never names `update_id`, and "Ran it, no
   errors" is not a check.
2. **Part 2, `MAX` on every column.** This builds a profile that may never have existed, with each field taken from
   a different row. The latest time is right; the profile values often aren't.
3. **Follow-up 1, "it doesn't really matter".** Gives no tie-breaker rule and doesn't see that the tied rows
   disagree.

The candidate's self-review ("Not sure about the follow-up answers", "Part 2 might be slow on a big table", "Should
have written more in the boxes") is right about the follow-ups and the empty boxes. It misses the two main problems:
part 1 is keyed on the wrong column, and part 2 mixes values across records. Part 2's problem is correctness, not
speed.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 1 | ran, 380 rows | nothing: ran first time. In SQLite, `SELECT * ... GROUP BY customer_id` fills the other columns from some row of the group; most engines reject it. |
| `dedup/p2` | 1 | ran, 380 rows | nothing: ran first time |

The attempt never used `WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` or a filter in an outer query, so
it doesn't show whether the candidate can write them.

## Time

12:30 of 21:00, with no pauses. Part 1 took about 5:20, part 2 about 5:20, and the follow-up about 1:50.
