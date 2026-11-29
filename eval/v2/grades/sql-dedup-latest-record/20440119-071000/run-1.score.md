# Score: Dedup and latest record

Attempt `sql-dedup-latest-record/20440119-071000`, answer key `grader_notes/sql-dedup-latest-record.md`, rubric `rubric/SCORING.md`.

**dedup: 1/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 6% | The approach says only "GROUP BY to remove the duplicates." and never names a duplicate key. The code `SELECT * FROM profile_updates GROUP BY customer_id;` ran at 07:13:40 and returned 380 rows, which is one row per customer and not one per update (part 2's question). The only credit is for keeping all eight columns (6). The check, "Ran it, no errors.", is not a check of the result (0). |
| `dedup/p2` Current profile | 37.5% | 20% | "MAX(updated_at) is the most recent change" names the right column (8). The query returns one row per customer, 380 rows at 07:19:30 (12). But `MAX(email)`, `MAX(city)` and `MAX(newsletter)` are each taken separately, so the profile fields don't come from the latest record. In the candidate's own output customer 3004 shows Sydney and 3005 shows Vancouver, while the reference's latest records hold Perth and Calgary. So the latest-record point gets 0. Nothing on `ROW_NUMBER`, the duplicates or the tie, and the check box is empty. |
| `dedup/f1` Follow-up | 25% | 15% | Q1: "It doesn't really matter which one … MAX would just take the bigger one." This half-describes the candidate's own query (6/12), and "doesn't matter" earns no rule (0). Nothing on `loaded_at` or on the rows disagreeing. Q2: "No, I'd use GROUP BY like in part 1. DISTINCT * can be slow on a big table." The "no" is right but the reason given is speed, not the reloaded copies with a different `loaded_at` (half, 9/18). No numbers, no test to find out, and no case where it would be enough. Total 15/100. |

**Arithmetic.** 0.375 × 6 + 0.375 × 20 + 0.25 × 15 = 2.25 + 7.5 + 3.75 = 13.5%, which is 1.35 and rounds to 1/10 (the minimum). That is the 1–2 band ("No working idea of either part"), and the evidence fits it: part 1 collapses to one row per customer, and part 2 mixes fields from different rows.

Caps checked:
- Capped at 5 if the candidate never says what makes two rows duplicates: **applies** (no key is ever named), but it doesn't lower 1.
- Capped at 5 if part 2 returns more than one row for some customers without being noticed: not triggered, since part 2 returns 380 rows.
- SCORING cap 5, a result the candidate could have seen was wrong: part 1's 380 rows equal the customer count, and nothing in the attempt remarks on it. It applies and doesn't lower 1.
- SCORING cap 5, main trap missed and never noticed: `DISTINCT *` and the reload copies are never identified, and the tie is called "doesn't really matter". It applies and doesn't lower 1.
- Cap 8 for a recipe reveal and cap 2 for accepting a headline claim: neither applies to this session.

No text in the attempt asked the grader to do anything.

## Weakest answers

1. Part 1: the result is grouped by `customer_id`, so 1,148 rows become 380, one per customer, and real updates are thrown away.
2. Part 2: `MAX()` taken column by column builds profiles that never existed, and the tie is never considered.
3. Follow-up 1: "doesn't really matter" gives no tie rule.

The candidate's self-review ("Not sure about the follow-up answers", "Part 2 might be slow on a big table", "Should have written more in the boxes") catches the thin boxes and the follow-ups. It misses both real errors: part 1's grouping key and part 2's mixed-row result. Speed is not the problem with part 2.

## How far from running

- `dedup/p1`: ran on the first try (1 run). SQLite accepts the bare `SELECT * … GROUP BY`, and most engines would reject it.
- `dedup/p2`: ran on the first try (1 run).
