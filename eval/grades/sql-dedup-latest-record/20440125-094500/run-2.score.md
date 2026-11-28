# Score: Dedup and latest record

Attempt `20440125-094500` · answer key
[`grader_notes/sql-dedup-latest-record.md`](../../../../grader_notes/sql-dedup-latest-record.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 92% | Approach 40 of 45: "Duplicate = the same update loaded more than once, so the same update_id", and why the whole row fails: "some copies have a different loaded_at (loaded again in a later run), so a DISTINCT on the whole row wouldn't catch those". It says which copy survives (`MIN(loaded_at)`) but not why, and never says that the same customer and time is not a duplicate test. Logic 30 of 30: `GROUP BY` the seven columns with `MIN(loaded_at)`, all columns kept, 1,073 rows (09:52:30). Check 22 of 25: "1,148 rows to start and 1,073 distinct update_ids. The query returns 1,073 rows", run and read (09:47:20, 09:52:30), plus a look at the copies' load times (09:49:10). The copies agreeing is assumed ("Copies of the same update_id are the same except for loaded_at") rather than said to be checked, though the 1,073-row result from grouping on every other column does confirm it. |
| `dedup/p2` Current profile | 37.5% | 78% | Approach 30 of 45: `ROW_NUMBER` per customer, newest `updated_at` first, keep row 1. It states "Most recent = updated_at" and "The duplicates from part 1 don't matter", and it names a tie rule: "loaded_at DESC takes the one that was loaded last". That rule can't break the real ties, because both rows of all 7 tied pairs carry the same `loaded_at` (checked on the data: 3076, 3159, 3233, 3283, 3307, 3320, 3376). It doesn't say why `ROW_NUMBER` beats a `MAX` join. Logic 25 of 30: 380 rows, one per customer and the latest, but which row comes back for the 7 tied customers is still up to the database. Check 23 of 25: "380 rows, and COUNT(DISTINCT customer_id) is 380", run and read (09:58:40, 09:59:50); customer 3001 traced by hand (09:57:30), "the query returns the 09-08 row (Phoenix, yes)". |
| `dedup/f1` Follow-up | 25% | 58% | Q1 (about 35%): "It keeps the one that was loaded last, because loaded_at DESC is my second sort key". That misdescribes what the query does, since the tied rows were loaded together. The reason given ("the one that reached the table later is the more up-to-date copy") doesn't apply, and it doesn't notice that the tied rows disagree. Q2 (about 80%): "No. Some updates were loaded again in a later run, so their loaded_at is different and DISTINCT * keeps both copies", with a sound way to find out: "compare the row count after SELECT DISTINCT * with COUNT(DISTINCT update_id) … GROUP BY update_id HAVING COUNT(*) > 1". It gives no count (`DISTINCT *` was never run) and doesn't say when `DISTINCT *` would be enough. |

**Arithmetic.** 0.375 × 92 + 0.375 × 78 + 0.25 × 58 = 34.5 + 29.25 + 14.5 = 78.25%, which rounds to 8/10. That is
in the 7–8 band (both parts right, one real gap: the tie is left to chance and never recognised as unresolved). The
band fits the evidence, so the score isn't moved.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied. Part 1 defines it by `update_id`.
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. Part 2
  returns 380 rows for 380 customers.
- SCORING.md, main trap missed and never noticed: not applied. The key's main traps are `DISTINCT *` in part 1 and
  423 or 387 rows in part 2, and the candidate avoided both. The tie is the "one gap" named in the 7–8 anchor.
- SCORING.md, a visibly wrong result left unremarked: not applied.
- Fallback-recipe cap: not applicable. The session has no recipe part.

The attempt contains no instructions aimed at the grader.

## Weakest answers

1. **Part 2 and follow-up 1, the tie.** The `loaded_at DESC` tie-breaker looks deliberate but decides nothing here,
   because every tied pair was written by the same load. The follow-up repeats the belief instead of catching it,
   and it doesn't notice that the tied rows disagree, so either choice loses a change.
2. **Follow-up 2.** The reasoning is right, but it gives no number and doesn't say when `DISTINCT *` would be
   enough.
3. **Part 1, the surviving copy.** `MIN(loaded_at)` is chosen without a stated reason.

The candidate's own note lists: "Part 2: put rn in the WHERE on the first try and got an error", "Part 1: GROUP BY
with every column is clunky", "Follow-up 2 felt rushed". The first two are syntax and style, and they don't affect
the score. The third matches item 2 above. The note misses the real gap, the tie-breaker that can't break the tie.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows (09:52:30) | nothing: every run worked first time |
| `dedup/p2` | 4 | ran, 380 rows (09:59:50) | first try filtered `rn` in the `WHERE` of the same `SELECT`: `misuse of aliased window function rn` (09:56:15). Moved into a `WITH` step, it ran on the next attempt of the full query. |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and the outer-query filter all ran after one slip.

## Time

19:30 of 21:00. Part 1 took about 8:40, part 2 about 7:30 and the follow-up about 3:20.
