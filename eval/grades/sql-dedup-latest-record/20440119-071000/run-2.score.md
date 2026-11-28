# Score: Dedup and latest record

Attempt `20440119-071000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 5% | Approach 2 of 45: "GROUP BY to remove the duplicates." It never says what makes two rows duplicates, and the Assuming box is empty. Logic 0 of 30: `SELECT * FROM profile_updates GROUP BY customer_id` gives one row per customer, which is part 2's question. The run at 07:13:40 returned 380 rows, not one row per `update_id`, and for each customer it shows the signup row. Check 0 of 25: "Ran it, no errors." is not a check of the result, and the 380 rows, one per customer, went unremarked. |
| `dedup/p2` Current profile | 37.5% | 15% | Approach 10 of 45: states "MAX(updated_at) is the most recent change", which is right. It takes `MAX` of every other column separately ("GROUP BY needs the other columns aggregated too, so MAX on those"), so email, city and newsletter don't come from the latest record. Duplicates and ties are never mentioned. Logic 5 of 30: 380 rows, one per customer, and `updated_at` is the right latest time, but the other columns are each column's largest value. In the grader's own check (run with `server.run_sql`), 201 of the 380 rows differ from the latest record in email, city or newsletter. For example, the attempt's run at 07:19:30 shows 3004 in "Sydney", and that customer's latest record says Perth. Check 0 of 25: the Check box is empty. |
| `dedup/f1` Follow-up | 25% | 10% | Q1: "It doesn't really matter which one, they're both from the same time. MAX would just take the bigger one." The key lists this as the weak answer: no rule and no reason, and it doesn't see that the two rows disagree. Q2: "No, I'd use GROUP BY like in part 1. DISTINCT * can be slow on a big table." The "no" is right but for the wrong reason. It doesn't say what `DISTINCT *` misses (the reloads whose `loaded_at` differs), gives no way to find out, and has no numbers. |

**Arithmetic.** 0.375 × 5 + 0.375 × 15 + 0.25 × 10 = 1.875 + 5.625 + 2.5 = 10.0%, which rounds to 1/10 (the
minimum). The 1–2 band is "no working idea of either part", and the evidence fits it: part 1 answers a different
question, and part 2 builds rows that mix columns from different records.

**Caps checked.** All of them are at or above the score, so none lowers it:
- "Never says what makes two rows duplicates" (cap 5): applies. It is never stated in any box or in the follow-up.
- "Part 2 returns more than one row for some customers and the candidate doesn't notice" (cap 5): does not apply. Part
  2 returns 380 rows for 380 customers.
- Main trap missed and never noticed (cap 5): applies. Part 1 doesn't use `update_id`, and the follow-up doesn't
  recover it.
- A result the candidate could have seen was wrong (cap 5): applies. Part 1 returned exactly one row per customer
  (380) when the task was to remove duplicate loads, and nothing in the attempt mentions it.
- Recipe shown before the setup (cap 8): does not apply. This session has no recipe part.
- Accepts the headline claim (cap 2): does not apply.

Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Part 1, the duplicate key.** `GROUP BY customer_id` collapses every customer to one row instead of removing
   repeat loads of the same `update_id`. Duplicates are never defined, and no check was done beyond "no errors".
2. **Part 2, a MAX on each column.** Taking `MAX(email)`, `MAX(city)` and `MAX(newsletter)` separately builds a
   profile that never existed, with each value taken from whichever row has the largest one. This needs
   `ROW_NUMBER() ... ORDER BY updated_at DESC` (or an equivalent) so the whole row comes from the latest record.
3. **Follow-up 1, the tie.** "It doesn't really matter" gives no rule. The tied rows say different things.

The candidate's own note: "Not sure about the follow-up answers", "Part 2 might be slow on a big table", "Should have
written more in the boxes." The first and third are fair. The second misses the real problem in part 2, which is
correctness (columns mixed from different rows), not speed. The note doesn't flag part 1 at all, though part 1 is the
weakest answer.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 1 | ran, 380 rows (07:13:40) | nothing. It ran on the first try. `SELECT * ... GROUP BY customer_id` works only because SQLite allows bare columns, and most engines reject it. |
| `dedup/p2` | 1 | ran, 380 rows (07:19:30) | nothing. It ran on the first try, and it is portable SQL. |

No `WITH`, window function or outer-query filter was attempted, so whether those would run is untested.
