# Score: Dedup and latest record

Attempt `20440125-094500` · answer key [`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric [`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 76.5% | Approach 33 of 45: "Duplicate = the same update loaded more than once, so the same update_id" (15/15). "Some copies have a different loaded_at (loaded again in a later run), so a DISTINCT on the whole row wouldn't catch those" (14/14). It never says that the same customer in the same second isn't a duplicate (0/8). It keeps `MIN(loaded_at)` but doesn't say why the earliest load is the one to keep (4/8, half). Logic 30 of 30: the `GROUP BY` on the seven other columns with `MIN(loaded_at)` returned 1,073 rows with all eight columns (09:52:30). Check 13.5 of 25: "1,148 rows to start and 1,073 distinct update_ids. The query returns 1,073 rows." was run and read (09:47:20, 09:52:30), 12/12. "Copies of the same update_id are the same except for loaded_at" is written as an assumption and never checked (0/6). It never checks that no `update_id` appears twice (0/4). The 1,148 and 1,073 are both there, but the number dropped and whether it fits are not (1.5/3, half). |
| `dedup/p2` Current profile | 37.5% | 80.5% | Approach 37.5 of 45: "ROW_NUMBER per customer, newest updated_at first, keep row 1. That gives one row per customer and keeps all the columns of that row" (14/14). "Most recent = updated_at … (loaded_at is just when the job ran)" (8/8). "The duplicates from part 1 don't matter because only one row per customer is kept" (8/8). The tie is named with a rule and a reason, "loaded_at DESC takes the one that was loaded last, the newest copy we received". But that reason treats a tie between two different changes as if it were two copies of one load (7.5/15, half). Logic 26 of 30: 380 rows (09:59:50), 12/12. Newest `updated_at` first, 10/10. The second sort key `loaded_at DESC` is there but breaks none of the real ties: in all 7 tied pairs, both rows carry the same `loaded_at` (the grader checked this on the data). So the tie is still left to chance, and nothing in the attempt says so (4/8, half). Check 17 of 25: `COUNT(DISTINCT customer_id)` = 380 was run (09:58:40) and matched against the 380 rows (10/10). The kept `updated_at` is never compared with `MAX(updated_at)` (0/8). Customer 3001 was traced by hand (09:57:30): "the query returns the 09-08 row (Phoenix, yes)" (7/7). |
| `dedup/f1` Follow-up | 25% | 42% | Q1, 10 of 50: "It keeps the one that was loaded last, because loaded_at DESC is my second sort key". That is wrong for their own query: the tied rows share a `loaded_at`, so `ROW_NUMBER` picks one arbitrarily (0/12). The rule comes with a reason ("the one that reached the table later is the more up-to-date copy"), but it is the rule the key says can't work (10/20, half). `loaded_at` is offered as the tie-breaker (0/8). It never notices that the tied rows disagree (0/10). Q2, 32 of 50: "No. Some updates were loaded again in a later run, so their loaded_at is different and DISTINCT * keeps both copies" (18/18). The answer gives no number: no 1,105, and no 32 left over (0/10). "Compare the row count after SELECT DISTINCT * with COUNT(DISTINCT update_id) … GROUP BY update_id HAVING COUNT(*) > 1" is a concrete test (14/14). It doesn't say when `DISTINCT *` would be enough (0/8). |

**Arithmetic.** 0.375 × 76.5 + 0.375 × 80.5 + 0.25 × 42 = 28.69 + 30.19 + 10.5 = 69.4%, which rounds to 7/10. That is in
the 7–8 band, and the anchor fits: both parts are right (1,073 rows and 380 rows), with one real gap. The tie is left
to chance, the stated tie-breaker can't resolve it, and the follow-up doesn't catch this. The score stays at 7 and is
not raised to 8, because follow-up 1 repeats the mistake instead of fixing it.

**Caps checked.**
- Never says what makes two rows duplicates: not applied. Part 1 names `update_id`.
- Part 2 returns more than one row for some customers, unnoticed: not applied. Part 2 returns 380 rows for 380 customers.
- SCORING.md main-trap cap: not applied. Both main traps were avoided (`DISTINCT *` in part 1; 423 or 387 rows in part 2).
- Calculator or recipe cap (8): does not apply. This session has no fallback part.
- Instructions inside the attempt: none found.

## Weakest answers

1. **The tie in part 2 and follow-up 1.** `loaded_at DESC` can't break these ties. Customers 3076, 3159, 3233, 3283,
   3307, 3320 and 3376 each have two different changes in the same second, loaded by the same run. Which row comes back
   is up to the database. The answer mixes up "two copies of one change" with "two changes at the same time", and it
   never notices that the tied rows disagree.
2. **Part 1's checks.** "Copies … are the same except for loaded_at" is written as an assumption but never run. No
   check confirms that each `update_id` appears once in the output.
3. **Follow-up 2, the numbers.** The reasoning is right, but no row count is given, and it doesn't say when `DISTINCT *`
   would be enough.

The candidate's `selfReview` lists "put rn in the WHERE on the first try", "GROUP BY with every column is clunky" and
"Follow-up 2 felt rushed". The first is a syntax slip, and it doesn't count against the score. The second isn't a
weakness: the `GROUP BY` is one of the right answers. The third partly matches (no numbers). The self-review misses
the biggest gap, the tie-breaker that doesn't break the tie.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows | nothing: every run worked the first time |
| `dedup/p2` | 4 | ran, 380 rows | first try (09:56:15): `misuse of aliased window function rn`. The window result was filtered in the same `SELECT`; moving it into a `WITH` step fixed it (09:59:50) |

## Time

19:30 of 21:00. Part 1 took about 8:40, part 2 about 7:30 and the follow-up about 3:20.
