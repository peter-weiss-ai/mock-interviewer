# Score: Dedup and latest record

Attempt `sql-dedup-latest-record/20440201-173000`, scored against `grader_notes/sql-dedup-latest-record.md` and `rubric/SCORING.md`.

**5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `dedup/p1` Remove the duplicates | 37.5% | 79% | Approach 37/45: "Duplicates are rows with the same update_id" (15), "a copy loaded in a later run has a different loaded_at (DISTINCT * leaves 1,105 rows, not 1,073)" (14), "keep the first load, which is the original" (8); never says same customer + same second is not a duplicate (0). Logic 30/30: `ROW_NUMBER() OVER (PARTITION BY update_id ORDER BY loaded_at)`, all eight columns, 1,073 rows (run 17:36:45). Check 12/25: counts run at 17:31:40 (1148, 1073) and read ("the query returns 1,073") (12); "The copies only differ in loaded_at" is an assumption, never checked (0); no check for a repeated `update_id` in the output (0); the 75 rows dropped never stated (0). |
| `dedup/p2` Current profile | 37.5% | 48% | Approach 27/45: chose the `MAX` join, "Simpler than a window function" (0); "Most recent = updated_at, not loaded_at" (8); "The duplicates don't matter here: the max time is the same whichever copy you look at" mentions the copies but the reason doesn't hold for a join, which returns every copy (4); tie rule "add update_id as a tie-breaker, since ids are assigned as changes come in" given only in follow-up 1 (15, took the prompt). Logic 14/30: run at 17:51:30 returned 423 rows for 380 customers, with 3010, 3012 and 3014 visibly repeated in the first rows, never noticed (0); newest `updated_at` (10); tie handled only in follow-up 1 (4). Check 7/25: no row count against customers (0), no `MAX` comparison (0); customer 3001 traced by hand at 17:48:20 and compared, "the query returns the 2043-09-08 row" (7). |
| `dedup/f1` Follow-up | 25% | 62% | Q1 20/50: "my query gives one record per customer; … it's whichever row the join hits first" is wrong for a `MAX` join, which keeps both (0); "the bigger id is the later one" is a rule with a reason (20); `loaded_at` not ruled out (0); doesn't say the tied rows disagree (0). Q2 42/50: "No … loaded_at is different and DISTINCT keeps both" (18); "1,105 rows but there are 1,073 update_ids. The extra 32" (10); "comparing the count after DISTINCT * with COUNT(DISTINCT update_id)" (14); no case where it would be enough (0). |

**Arithmetic.** 0.375 × 79 + 0.375 × 48 + 0.25 × 62 = 29.6 + 18.0 + 15.5 = 63.1%, rounds to 6/10. That is in the 5–6 band, which matches the anchor "423 … rows in part 2". Caps:

- *Capped at 5 if the candidate never says what makes two rows duplicates*: not applied. Part 1 says "the same update_id".
- *Capped at 5 if part 2 returns more than one row for some customers and the candidate doesn't notice*: **applied**. The query returned 423 rows (run 17:51:30, repeats visible in the first 25 rows), and follow-up 1 says "my query gives one record per customer".
- SCORING.md cap 5 (more rows than entities, unremarked): applies for the same reason.
- Cap 8 (setup only after a fallback recipe): not applicable, since the session has no recipe part.
- Cap 2: not applicable.

Final: **5/10**.

Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Part 2, the `MAX` join (48%).** It returned 423 rows for 380 customers, and the candidate didn't catch it in the part or in the follow-up. Duplicate copies and tied rows both come back. A `COUNT(*)` against `COUNT(DISTINCT customer_id)` would have shown it.
2. **Follow-up 1, what the query keeps.** It says the join keeps one row on a tie. It keeps both.
3. **Part 1 check.** The candidate never checked that the copies of an id agree, which their approach relies on.

The self-review says "Follow-up 1: wasn't completely sure which row the join keeps on a tie." That doubt was right, and the problem is larger than they thought: the join keeps every row. They also list "tried QUALIFY first" for part 1, but that is syntax and costs nothing. They name part 2 ("Lost my thread after the pause"), but not the 423 rows themselves.

## How far from running

- `dedup/p1`: ran after 2 tries. `QUALIFY` failed at 17:35:20 with `near "ROW_NUMBER": syntax error`, and the CTE with `WHERE rn = 1` ran at 17:36:45.
- `dedup/p2`: ran on the first try (17:51:30). The SQL is valid, but the logic is wrong.
