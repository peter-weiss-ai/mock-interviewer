# Score: Dedup and latest record

Attempt `20440119-071000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 5% | Approach 2 of 45: "GROUP BY to remove the duplicates." It never says what makes two rows duplicates, and the "Assuming" box is empty. Logic 0 of 30: `GROUP BY customer_id` returns one row per customer (380 rows in the 07:13:40 run), which is part 2's question; the answer key lists 380 as a wrong answer, and 1,073 real updates are needed. Check 0 of 25: "Ran it, no errors." The run showed 380 rows for a 1,148-row table, and nothing in the attempt questions that. |
| `dedup/p2` Current profile | 37.5% | 15% | Approach 10 of 45: "MAX(updated_at) is the most recent change" correctly names `updated_at` as the time to sort on. But "GROUP BY needs the other columns aggregated too, so MAX on those" builds each row from several records, and nothing is said about duplicates or ties. Logic 5 of 30: one row per customer with the right latest `updated_at`, but `MAX(email)`, `MAX(city)` and `MAX(newsletter)` each take the alphabetically largest value from any of the customer's records. The candidate's own run (07:19:30) shows customer 3004 with city "Sydney", which is that customer's signup city in the part 1 run; the latest record says otherwise. My check found 201 of 380 customers with at least one field that doesn't match their latest record. Check 0 of 25: the check box is empty. |
| `dedup/f1` Follow-up | 25% | 10% | Q1: "It doesn't really matter which one, they're both from the same time. MAX would just take the bigger one." The answer key lists "it doesn't matter" as the weak answer. There's no rule, it doesn't notice that the tied rows disagree, and it misreads its own query, which takes the largest value of each column separately rather than keeping a record. Q2: "No, I'd use GROUP BY like in part 1. DISTINCT * can be slow on a big table." The "no" is right, but the reason is speed. It doesn't say that `loaded_at` differs between copies, gives no way to find out, and points back to a part 1 that is itself wrong. |

**Arithmetic.** 0.375 × 5 + 0.375 × 15 + 0.25 × 10 = 1.875 + 5.625 + 2.5 = 10.0%, which rounds to 1/10 (the
minimum). That is in the 1–2 band ("no working idea of either part"), which fits the evidence: neither query gives the
asked-for result, and no check was made.

**Caps checked.**
- Key: "Capped at 5 if the candidate never says what makes two rows duplicates." Applies: no duplicate key is named
  anywhere in the attempt. It changes nothing, since the score is already below 5.
- Key: "Capped at 5 if part 2 returns more than one row for some customers and the candidate doesn't notice." Doesn't
  apply: the part 2 query returns 380 rows, one per customer. Its failure is mixed-up rows, not extra rows.
- Rubric: main trap missed and never noticed (cap 5). Applies: `update_id` as the duplicate key and the tie are never
  raised. No effect.
- Rubric: a result the candidate could have seen was wrong (cap 5). Applies to part 1: 380 rows "with every real
  update" in it, when the table has 1,148 rows and each customer has several changes, was never questioned. No effect.
- Recipe or fallback cap (8): not relevant, since this session has no fallback part.
- Nothing in the attempt or the runs log tried to give the grader instructions.

## Weakest answers

1. **Part 1, the duplicate test.** Grouping by `customer_id` throws away every real change except one per customer.
   No duplicate key was named, and the 380-row result went unnoticed.
2. **Part 2, MAX on every column.** It returns a profile that may never have existed: the latest time, joined with
   whichever email, city and newsletter value is largest alphabetically.
3. **Follow-ups.** "It doesn't really matter" on the tie, and "can be slow" as the reason against `DISTINCT *`.

The candidate's self-review says: "Not sure about the follow-up answers", "Part 2 might be slow on a big table", and
"Should have written more in the boxes." The first and third are fair. The second misses the problem: part 2 is wrong
rather than slow. The self-review doesn't mention part 1, which has the biggest gap.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 1 | ran, 380 rows | nothing. `SELECT * ... GROUP BY customer_id` runs only because SQLite fills the other columns from some row of each group; most engines reject it |
| `dedup/p2` | 1 | ran, 380 rows | nothing: it ran the first time |

Neither part used `WITH`, `ROW_NUMBER() OVER (...)` or a filter on a window result, so it's not known whether the
candidate can write them.

## Time

12:30 of 21:00. Part 1 took about 5:20, part 2 about 5:20 and the follow-up about 1:50. More than 8 minutes were left.
