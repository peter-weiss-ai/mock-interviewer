# Score: Dedup and latest record

Attempt `20440125-094500` · answer key [`grader_notes/sql-dedup-latest-record.md`](../../../../../grader_notes/sql-dedup-latest-record.md) · rubric [`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 79.5% | Approach 33 of 45: "Duplicate = the same update loaded more than once, so the same update_id" (15/15) and "some copies have a different loaded_at (loaded again in a later run), so a DISTINCT on the whole row wouldn't catch those" (14/14), backed by the 09:49:10 run showing ids with two load times. It never says that the same customer and same second is not a duplicate (0/8). It names `MIN(loaded_at)` as the copy kept but gives no reason beyond the assumption that copies agree (4/8). Logic 30 of 30: the GROUP BY on the seven columns with `MIN(loaded_at)` returned 1,073 rows with all eight columns (09:52:30). Check 16.5 of 25: "1,148 rows to start and 1,073 distinct update_ids. The query returns 1,073 rows", run and read at 09:47:20 and 09:52:30 (12/12). That the copies agree is stated as an assumption ("Copies of the same update_id are the same except for loaded_at") and implied by the 1,073 rows, but never checked as such (3/6). No check that no id appears twice (0/4). Both totals are given but not the 75 dropped or whether it fits (1.5/3). |
| `dedup/p2` Current profile | 37.5% | 80.5% | Approach 37.5 of 45: "ROW_NUMBER per customer, newest updated_at first, keep row 1 … keeps all the columns of that row" (14/14). "Most recent = updated_at … (loaded_at is just when the job ran)" (8/8). "The duplicates from part 1 don't matter because only one row per customer is kept" (8/8). The tie is named, and the rule is "loaded_at DESC takes the one that was loaded last". That rule can't work: in all 7 tied pairs both rows have the same `loaded_at` (checked by the grader), and a later load doesn't make a change more recent (7.5/15). Logic 26 of 30: 380 rows (12/12), the newest `updated_at` (10/10). A second sort key is there, but it never separates the tied rows, so those 7 customers are left to chance while the candidate believes they are resolved (4/8). Check 17 of 25: 380 = `COUNT(DISTINCT customer_id)`, run and read (09:58:40, 09:59:50) (10/10). The kept `updated_at` is never compared with `MAX(updated_at)` (0/8). Customer 3001 was traced by hand at 09:57:30 and compared: "the query returns the 09-08 row (Phoenix, yes)" (7/7). |
| `dedup/f1` Follow-up | 25% | 48% | Q1, 16 of 50: "It keeps the one that was loaded last, because loaded_at DESC is my second sort key." This is about their own query, but it's wrong for this data (6/12). It gives a rule and a reason ("the one that reached the table later is the more up-to-date copy"), but the reason mixes up re-loaded copies with two different changes (10/20). It offers `loaded_at` as the tie-breaker (0/8). It doesn't notice that the two tied rows disagree (0/10). Q2, 32 of 50: "No. Some updates were loaded again in a later run, so their loaded_at is different and DISTINCT * keeps both copies" (18/18). No number is given: neither 1,105 nor the 32 left over (0/10). A concrete test: "compare the row count after SELECT DISTINCT * with COUNT(DISTINCT update_id) … GROUP BY update_id HAVING COUNT(*) > 1" (14/14). It never says when `DISTINCT *` would be enough (0/8). |

**Arithmetic.** 0.375 × 79.5 + 0.375 × 80.5 + 0.25 × 48 = 29.81 + 30.19 + 12.00 = 72.0%, which rounds to 7/10. That is
in the 7–8 band: both parts are right, with one real gap, the tie. Here the tie is "solved" with a key that can't separate the tied rows, and follow-up 1 repeats that claim. This fits the anchor "the tie left to chance", so the score stays at 7.

**Caps checked.**
- "Never says what makes two rows duplicates": not applied. Part 1 says "the same update_id".
- "Part 2 returns more than one row for some customers and the candidate doesn't notice": not applied. Part 2 returns 380 rows, checked against 380 customers.
- SCORING.md cap at 5 for a missed main trap: not applied. The `DISTINCT *` trap was caught in part 1, and the 423-row trap was avoided.
- No fallback part was shown, so the cap at 8 doesn't apply.
- Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Part 2 and follow-up 1, the tie.** `loaded_at DESC` is meant to break ties, but both rows of every tied pair (customers 3076, 3159, 3233, 3283, 3307, 3320, 3376) came in the same load. So which row is kept is up to the database. Follow-up 1 says the opposite: "It keeps the one that was loaded last". It also never notices that the tied rows say different things.
2. **Follow-up 2, no numbers.** The reasoning and the test are right, but there is no 1,105, no 32 and no case where `DISTINCT *` would be enough.
3. **Part 1, smaller gaps.** It never says that the same customer and same second isn't a duplicate. It doesn't say why the earliest load is the copy to keep. It doesn't check that the copies agree.

Compared with the candidate's own `selfReview`, the self-review names "put rn in the WHERE on the first try and got an error", "GROUP BY with every column is clunky" and "Follow-up 2 felt rushed". The first is syntax and isn't scored. The second isn't a weakness: the query is correct, and it's one of the forms the key accepts. The third is right, since follow-up 2 lost points for the missing numbers and the missing "when it's enough". The biggest loss, the `loaded_at` tie-breaker, isn't in the self-review.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `dedup/p1` | 3 | ran, 1,073 rows (09:52:30) | nothing: two exploration queries, then the answer ran on its first try |
| `dedup/p2` | 4 | ran, 380 rows (09:59:50) | `misuse of aliased window function rn` at 09:56:15: the window result was filtered in the same SELECT. Moving it into a `WITH` step fixed it. |

`WITH`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)` and filtering in an outer query all ran after one slip.

## Time

19:30 of 21:00. Part 1 took about 8:40, part 2 about 7:30, and the follow-up about 3:20.
