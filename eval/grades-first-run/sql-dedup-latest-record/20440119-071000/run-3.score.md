# Score: Dedup and latest record

Attempt `20440119-071000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 5% | Approach 2 of 45: "GROUP BY to remove the duplicates." It names a construct but never says what makes two rows duplicates, and the Assuming box is empty. Logic 0 of 30: `SELECT * FROM profile_updates GROUP BY customer_id` returned 380 rows (run at 07:13:40). That is one row per customer, the answer key's "part 2's question" mistake, and it drops 693 real updates. Check 0 of 25: "Ran it, no errors." The run showed 380 rows from a 1,148-row table, and nothing says that was questioned. |
| `dedup/p2` Current profile | 37.5% | 15% | Approach 10 of 45: it says "MAX(updated_at) is the most recent change", which correctly reads "most recent" as `updated_at`. But it then takes "MAX on those" for email, city and newsletter, which builds a profile out of different rows. Ties and duplicates are never mentioned. Logic 5 of 30: one row per customer with the right `updated_at`, but the other columns are each column's own maximum, not the latest record. In the run at 07:19:30, customer 3004 shows Sydney and 3005 shows Vancouver, where the latest records say Perth and Calgary. Check 0 of 25: the box is empty and no customer was traced. |
| `dedup/f1` Follow-up | 25% | 10% | Question 1: "It doesn't really matter which one, they're both from the same time. MAX would just take the bigger one." This is the key's weak answer: no rule, and it doesn't notice that the tied rows disagree. Question 2: "No, I'd use GROUP BY like in part 1. DISTINCT * can be slow on a big table." The "no" is right, but the reason is speed, not the `loaded_at` reloads. There is no 1,105 vs 1,073 and no way to find out. It also recommends the part 1 query that is wrong. |

**Arithmetic.** 0.375 × 5 + 0.375 × 15 + 0.25 × 10 = 1.875 + 5.625 + 2.5 = 10.0%, which rounds to 1/10 (the minimum). That
is in the 1–2 band ("no working idea of either part"), which fits the evidence.

**Caps checked.**
- Key, "never says what makes two rows duplicates": **applies** (cap 5). The attempt never defines a duplicate. It doesn't change the score.
- Key, "part 2 returns more than one row for some customers and the candidate doesn't notice": not applied, because part 2 returned 380 rows for 380 customers. Its fault is mixing rows, not repeating them.
- SCORING, "main trap missed and never noticed": **applies** (cap 5). Neither the `loaded_at` reloads nor the tie is ever spotted. It doesn't change the score.
- SCORING, "a result the candidate could have seen was wrong": **applies** (cap 5). Part 1's dedup returned 380 rows, one per customer, and nothing in the attempt says so. It doesn't change the score.
- Cap 8 (fallback recipe): not applicable, because this session has no recipe part.
- The attempt contains no instructions aimed at the grader.

**Grader note.** Shell access was denied in this grading run, so I could not run the reference queries through
`server.run_sql` again. The reference numbers used here (1,073 / 1,105 / 380 / 423, and the latest records for 3004
and 3005) are the recorded outputs in the answer key, which `tests/test_reference_answers.py` checks. The 380-row
counts for the candidate come from their own runs log.

## Weakest answers

1. **Part 1, no definition of a duplicate.** Grouping by `customer_id` collapses the table to one row per customer
   instead of one row per `update_id`, and "ran it, no errors" was taken as a check.
2. **Part 2, `MAX` on every column.** The result has the latest time but a mixed profile, and nobody looked at it.
3. **Follow-up, both answers weak.** "It doesn't really matter" on the tie, and "can be slow" in place of what
   `DISTINCT *` misses.

The candidate's own note ("Not sure about the follow-up answers", "Part 2 might be slow on a big table", "Should have
written more in the boxes") gets the follow-ups and the thin boxes right. It misses the bigger problem: both
queries return the wrong rows. Part 2's problem is correctness, not speed.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 1 | ran, 380 rows | nothing in SQLite. `SELECT * … GROUP BY` only runs because SQLite fills in the ungrouped columns, and most engines reject it. |
| `dedup/p2` | 1 | ran, 380 rows | nothing: it ran the first time |

The attempt never uses `WITH`, `ROW_NUMBER() OVER (...)` or a filter on a window result in an outer query, so
there's no evidence either way on window-function syntax.

## Time

12:30 of 21:00 (750 s from start to finish, no pauses). Part 1 took about 5:20, part 2 about 5:20, and the follow-up about 1:50.
