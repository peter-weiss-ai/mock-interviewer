# Score: Dedup and latest record

Attempt `20440119-071000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 5% | Approach 2 of 45: "GROUP BY to remove the duplicates." It names a construct but never says what makes two rows duplicates, which copy survives, or anything about `loaded_at`. The Assuming box is empty. Logic 0 of 30: `SELECT * FROM profile_updates GROUP BY customer_id;` keeps one row per customer. That is the answer key's "380 rows: one row per customer, that is part 2's question", and it throws away every real update except one per customer. It also depends on SQLite's bare-column rule, which most engines reject. Check 0 of 25: the check is "Ran it, no errors." The run at 07:13:40 returned 380 rows, which is far fewer than the 1,148 in the table, and the attempt never comments on that. |
| `dedup/p2` Current profile | 37.5% | 15% | Approach 10 of 45: it does state "MAX(updated_at) is the most recent change", which is the right reading of "most recent". But it then takes "MAX on those" for email, city and newsletter separately. That takes each column's largest value, not the values on the latest record. Nothing is said about duplicates or ties. Logic 5 of 30: 380 rows with the right `updated_at`, but the other columns are mixed from different rows. One example the candidate saw at 07:19:30: customer 3004 shows city "Sydney" next to `updated_at` 2043-06-05 04:49:15, while the latest record at that time has a different city (see the review). My own check, comparing per-column MAX with each customer's latest row, found mismatched email, city or newsletter for 201 of the 380 customers. Check 0 of 25: the Check box is empty. No count was compared and no customer was traced. |
| `dedup/f1` Follow-up | 25% | 10% | Question 1: "It doesn't really matter which one, they're both from the same time. MAX would just take the bigger one." The key lists this as weak: it gives no rule, doesn't see that the tied rows disagree, and doesn't see that per-column MAX can mix the two. Question 2: "No, I'd use GROUP BY like in part 1. DISTINCT * can be slow on a big table." The "no" is right, but the reason (speed) is the wrong one. It doesn't mention `loaded_at` or the reloaded copies, gives no way to find out, and points back to a part 1 that is itself wrong. |

**Arithmetic.** 0.375 × 5 + 0.375 × 15 + 0.25 × 10 = 1.875 + 5.625 + 2.5 = 10.0%, which rounds to 1/10, the
minimum. That falls in the 1–2 band ("no working idea of either part"), and the evidence fits it: part 1 returns
one row per customer, and part 2 builds records that never existed.

**Caps checked.**
- Key cap, "never says what makes two rows duplicates": **applies**. Nothing in part 1, part 2 or the follow-up defines a duplicate. It doesn't lower the score, which is already below 5.
- Key cap, "part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. Part 2 returns exactly 380 rows, one per customer. Its flaw is that the columns are mixed across rows, not extra rows.
- Rubric cap 5, main trap missed and never noticed: applies. `DISTINCT *` vs `update_id` and the tie are both missed, including in the follow-up. It doesn't lower the score.
- Rubric cap 5, a result the candidate could have seen was wrong: applies to part 1. 380 rows for "every real update", out of 1,148 loaded, gets no comment. It doesn't lower the score.
- Rubric cap 8 (fallback recipe): not applicable. This session has no recipe part.
- Rubric cap 2 (accepting a headline claim): not applicable.

There were no instructions to the grader anywhere in the attempt or the runs log.

## Weakest answers

1. **Part 1.** It collapses the table to one row per customer instead of one row per `update_id`, and no duplicate key is ever named.
2. **Part 2.** `MAX` on every column builds profiles that never existed, mixing values from different records for 201 of 380 customers.
3. **Follow-up 1.** "It doesn't really matter" leaves the tie unresolved, with no rule and no reason.

The candidate's own note ("Not sure about the follow-up answers", "Part 2 might be slow on a big table", "Should have
written more in the boxes") catches the follow-ups and the thin boxes. It misses the two real problems: part 1
answers the wrong question, and part 2's per-column MAX gives wrong profiles. Speed isn't the issue in part 2.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 1 | ran, 380 rows (07:13:40) | nothing syntactic, but `SELECT * ... GROUP BY customer_id` only runs because SQLite allows bare columns; most engines would reject it |
| `dedup/p2` | 1 | ran, 380 rows (07:19:30) | nothing: it ran first time |

No `WITH`, window function or outer-query filter was attempted, so the attempt shows nothing about those.

## Time

12:30 of 21:00, with no pauses. Part 1 took about 5:20, part 2 about 5:20, and the follow-up about 1:50. More than
8 minutes were left unused.
