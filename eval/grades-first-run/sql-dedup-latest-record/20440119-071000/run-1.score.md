# Score: Dedup and latest record

Attempt `20440119-071000` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 5% | Approach 5 of 45: names a construct ("GROUP BY to remove the duplicates.") but never says what makes two rows duplicates, which copy survives, or why; the Assuming box is empty. Logic 0 of 30: `GROUP BY customer_id` returns one row per customer (380 rows in the 07:13:40 run), which is part 2's question; it throws away 693 real updates, where the key's answer is one row per `update_id`. Check 0 of 25: "Ran it, no errors." is not a check, and the 380 rows were never compared with the table's row count or with `COUNT(DISTINCT update_id)`. |
| `dedup/p2` Current profile | 37.5% | 17% | Approach 12 of 45: states "MAX(updated_at) is the most recent change", which is right, but the reasoning "GROUP BY needs the other columns aggregated too, so MAX on those" is the error: each `MAX` picks its own column independently, so email, city and newsletter don't come from the latest record. Nothing on ties or duplicates. Logic 5 of 30: one row per customer with the right `updated_at`, but the profile fields are a mix of different records. The 07:19:30 run's own first rows show it: 3004 comes back with city "Sydney" (its latest record says Perth) and 3005 with "Vancouver" (latest record: Calgary). A grader's comparison against the reference (one `ROW_NUMBER` row per customer) finds 201 of 380 customers with at least one field that differs. Check 0 of 25: the Check box is empty; nothing was traced by hand. |
| `dedup/f1` Follow-up | 25% | 10% | Question 1: "It doesn't really matter which one, they're both from the same time. MAX would just take the bigger one." This is the key's weak answer (no rule), and it misdescribes the candidate's own query, which keeps neither record but takes the larger value of each column separately. Question 2: "No, I'd use GROUP BY like in part 1. DISTINCT * can be slow on a big table." The "no" is right but for the wrong reason: it doesn't say that `loaded_at` differs on the 32 reloaded updates, gives no way to find out, and points back to a part 1 that is itself wrong. |

**Arithmetic.** 0.375 × 5 + 0.375 × 17 + 0.25 × 10 = 1.875 + 6.375 + 2.5 = 10.75%, which rounds to 1/10. That is
in the 1–2 band ("no working idea of either part"), and the evidence fits it: part 1 answers a different question,
and part 2 returns one row per customer but not anyone's actual record. It stays at 1 and isn't moved to the top of
the band: the only part with partial credit (part 2's `updated_at`) is outweighed by the fields that come from the
wrong record, and there is no check anywhere.

**Caps checked.**

- Key, "capped at 5 if the candidate never says what makes two rows duplicates": applies. No part of the attempt
  defines a duplicate. It doesn't lower the score, which is already below 5.
- Key, "capped at 5 if part 2 returns more than one row for some customers and the candidate doesn't notice": doesn't
  apply. The part 2 query returns 380 rows for 380 customers. Its error is a different one: fields mixed from
  different records.
- SCORING.md, main trap missed and never noticed (cap 5): applies, because `DISTINCT *` is rejected only on the
  grounds of speed, and the tie is waved away. It doesn't lower the score.
- SCORING.md, a result the candidate could have seen was wrong (cap 5): applies. Part 1's 380 rows are one per
  customer, which is far too few for a table of every update, and nothing in the attempt says so. It doesn't lower the
  score.
- Fallback recipe (cap 8) and accepting the headline claim (cap 2): not relevant. This session has no recipe part and
  no headline claim.

The attempt and runs log contain no instructions aimed at the grader.

## Weakest answers

1. **Part 1 collapses to one row per customer.** `GROUP BY customer_id` deletes real updates instead of reloaded
   copies, and a duplicate is never defined (the key is `update_id`).
2. **Part 2 mixes records.** Taking `MAX` of email, city and newsletter separately makes profiles that never existed.
   `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, <tie-breaker>)` keeps a whole row.
3. **Follow-up 1, the tie.** "It doesn't really matter" gives no rule, and the candidate doesn't see that their own
   query keeps neither row.

The candidate's `selfReview` names "Not sure about the follow-up answers", which matches the third point. "Part 2
might be slow on a big table" misses the real problem, which is correctness, not speed. "Should have written more in
the boxes" is fair: the empty Assuming and Check boxes cost most of the approach and check shares. Neither note
spots part 1 returning one row per customer.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 1 | ran, 380 rows | nothing in the syntax. `SELECT * ... GROUP BY customer_id` runs only because SQLite fills the other columns from some row of the group, and most engines reject it |
| `dedup/p2` | 1 | ran, 380 rows | nothing: ran first time |

`WITH`, window functions and filtering in an outer query never came up, so this attempt shows nothing about whether
they would run.

## Time

12:30 of 21:00. Part 1 took about 5:20, part 2 about 5:20, and the follow-up about 1:50.
