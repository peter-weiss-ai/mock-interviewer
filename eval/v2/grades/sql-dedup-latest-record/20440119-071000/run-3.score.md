# Score: Dedup and latest record

Attempt `20440119-071000` · answer key [`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 6% | Approach 0 of 45: the only words are "GROUP BY to remove the duplicates."; it never says what makes two rows duplicates, and the assumptions box is empty. Logic 6 of 30: `SELECT * FROM profile_updates GROUP BY customer_id` returned 380 rows (run 07:13:40), one per customer and not one per update (the key lists 380 as a wrong answer, which is part 2's question), so the 24 points for one row per `update_id` earn none; all eight columns are kept (6). Check 0 of 25: "Ran it, no errors." is not a check, and the 380 in the run was not read against anything. |
| `dedup/p2` Current profile | 37.5% | 20% | Approach 8 of 45: "MAX(updated_at) is the most recent change" names `updated_at` (8); no `ROW_NUMBER`, nothing on part 1's copies, nothing on ties. Logic 12 of 30: one row per customer, 380 rows (run 07:19:30) (12); but `MAX(email)`, `MAX(city)`, `MAX(newsletter)` take each column's largest value on its own, so the row is not the latest record (none of the 10). A grader check, not something the candidate saw: for 201 of the 380 customers the email, city or newsletter differs from the latest record, e.g. 3004 shows "Sydney" in the run. No tie-breaker (0 of 8). Check 0 of 25: the check box is empty. |
| `dedup/f1` Follow-up | 25% | 15% | Q1 (6 of 50): "It doesn't really matter which one, they're both from the same time. MAX would just take the bigger one." The last sentence half describes the candidate's own query (6 of 12), but "doesn't really matter" is the key's weak answer: no rule (0 of 20), nothing on `loaded_at` (0 of 8), and it doesn't see that the tied rows disagree (0 of 10). Q2 (9 of 50): "No, I'd use GROUP BY like in part 1. DISTINCT * can be slow on a big table." Says no but gives speed as the reason, not what `DISTINCT *` misses (half, 9 of 18); no numbers, no test, nothing on when it would be enough. |

**Arithmetic.** 0.375 × 6 + 0.375 × 20 + 0.25 × 15 = 2.25 + 7.5 + 3.75 = 13.5%, so 1.35, which rounds to 1/10. That
puts it in the 1–2 band ("no working idea of either part"), which fits the evidence. Part 1 collapses to one row per
customer, and part 2 mixes columns from different rows. It is not moved within the band.

**Caps checked.**
- Key, "never says what makes two rows duplicates" (cap 5): applies, since no definition appears anywhere. It changes nothing because the score is already below 5.
- Key, "part 2 returns more than one row for some customers and the candidate doesn't notice" (cap 5): not applied, because part 2 returned 380 rows for 380 customers. The fault is a different one: the columns come from different rows.
- SCORING.md, main trap missed and never noticed (cap 5): applies to both traps (`DISTINCT *` and reloaded copies were never discussed, and the tie was waved off as "doesn't really matter"). It changes nothing.
- SCORING.md, a visibly wrong result left unremarked (cap 5): part 1's 380 rows are fewer than the 1,148 in the table and equal the number of customers, which the candidate could have seen was the wrong grain. It applies but changes nothing.
- Fallback-recipe cap (8) and headline-claim cap (2): not relevant to this session.
- Nothing in the attempt or the runs log addressed the grader.

## Weakest answers

1. **Part 1, the definition of a duplicate.** `GROUP BY customer_id` keeps one row per customer (380), not one per
   change. The key, `update_id`, is never named.
2. **Part 2, the record.** `MAX` on every column builds a profile that never existed, made from pieces of different
   rows.
3. **Follow-up 1, the tie.** "It doesn't really matter" gives no rule and misses that the tied rows disagree.

The candidate's own note: "Not sure about the follow-up answers", "Part 2 might be slow on a big table", "Should have
written more in the boxes." The first and third are fair. The second points at speed, but the real problem in part 2
is correctness: the columns don't come from the same row. The note misses part 1's wrong grain altogether.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 1 | ran, 380 rows | nothing; it ran first time (bare `SELECT * ... GROUP BY` works only in SQLite) |
| `dedup/p2` | 1 | ran, 380 rows | nothing; it ran first time |

No `WITH`, `ROW_NUMBER() OVER (...)` or outer-query filter was tried, so there is no evidence either way on that syntax.

## Time

12:30 of 21:00 used (finished at 750 s, no pause, no overtime). Part 1 was left at 5:20, part 2 at 10:40.
