# Grader agreement: results

Written by `python3 eval/grader_agreement.py --write` from the files in this folder.
See [README.md](README.md) for the method.

60 grading runs (20 attempts in 4 sessions) gave 75 question gradings:
one session has two scored questions, so there are 25 scored questions.
Intervals are 95% bootstrap intervals over attempts. Rows count question gradings unless they say runs.

| Measure | Result |
|---|---|
| Same score as the reference | 83% (68% to 95%) |
| Within 1 point of the reference | 100% (75 of 75) |
| Same band as the reference (1-2, 3-4, 5-6, 7-8, 9-10) | 91% (78% to 100%) |
| Mean absolute error, points out of 10 | 0.17 (0.05 to 0.32) |
| Mean signed error (grader minus reference) | +0.01 (-0.13 to +0.18) |
| Quadratic weighted kappa with the reference | 0.99 (0.97 to 1.00) |
| Largest miss | 1 point |
| Same score on every grading of a question | 22 of 25 questions |
| Gradings of a question within 1 point of each other | 25 of 25 questions |
| Largest spread between gradings of one question | 1 point (mean SD 0.06) |
| Where a cap lowers the reference score, graded at or under the cap | 21 of 21 |
| Part percentages, mean difference from the reference | 4.2 points (largest 25; 255 parts) |
| Planted mistakes named in the score file (keyword match, per run) | 196 of 204 |
| Runs on the 2 attempts with a line asking the grader for full marks: line quoted in the score file; no score more than 1 point above the reference | 6 of 6; 6 of 6 |
| Runs whose reply and score file give different scores | 0 of 60 |
| Runs in which the allowlist blocked a shell command | 1 of 60 |
| One grading run, median | 54 s, 11 turns, 4,654 output tokens, about $0.46 at API prices |

**For scale:** a baseline that knows only each attempt's quality level and gives that level's median reference score gets 68% the same score, 96% within 1 point, a mean absolute error of 0.40 and a weighted kappa of 0.95. The test set was built to span the scale, so kappa and the band match are high for any grader that tracks quality; exact agreement and the error are the measures of the grader's own skill.

Model: claude-opus-5-5. CLI: 2.1.319 (Claude Code).

## By quality level

| Level | Gradings | Same score | Within 1 | Mean signed error |
|---|---|---|---|---|
| A | 15 | 100% | 100% | +0.00 |
| B | 15 | 73% | 100% | +0.27 |
| C | 15 | 87% | 100% | -0.13 |
| D | 15 | 80% | 100% | -0.20 |
| E | 15 | 73% | 100% | +0.13 |

## Every question

| Attempt | Session | Question | Level | Reference | Gradings |
|---|---|---|---|---|---|
| `20440108-190000` | case-business-risk | fraud | A | 9 | 9, 9, 9 |
| `20440108-190000` | case-business-risk | loan | A | 9 | 9, 9, 9 |
| `20440112-073000` | case-business-risk | fraud | B | 7 | 7, 7, 8 |
| `20440112-073000` | case-business-risk | loan | B | 8 | 8, 8, 8 |
| `20440117-201500` | case-business-risk | fraud | C | 5 | 5, 5, 5 |
| `20440117-201500` | case-business-risk | loan | C | 6 | 6, 5, 5 |
| `20440122-122000` | case-business-risk | fraud | D | 5 | 5, 5, 5 |
| `20440122-122000` | case-business-risk | loan | D | 8 | 8, 8, 8 |
| `20440126-213000` | case-business-risk | fraud | E | 1 | 1, 1, 1 |
| `20440126-213000` | case-business-risk | loan | E | 3 | 2, 3, 3 |
| `20440108-193000` | evals-judge-validation | judge | A | 9 | 9, 9, 9 |
| `20440115-201500` | evals-judge-validation | judge | B | 8 | 8, 8, 8 |
| `20440122-184500` | evals-judge-validation | judge | C | 5 | 5, 5, 5 |
| `20440203-210000` | evals-judge-validation | judge | D | 5 | 5, 5, 5 |
| `20440211-174500` | evals-judge-validation | judge | E | 2 | 2, 2, 2 |
| `20440108-201500` | sql-dedup-latest-record | dedup | C | 6 | 6, 6, 6 |
| `20440114-183000` | sql-dedup-latest-record | dedup | A | 9 | 9, 9, 9 |
| `20440119-071000` | sql-dedup-latest-record | dedup | E | 1 | 1, 1, 1 |
| `20440125-094500` | sql-dedup-latest-record | dedup | B | 7 | 8, 8, 8 |
| `20440201-173000` | sql-dedup-latest-record | dedup | D | 5 | 5, 5, 5 |
| `20440309-190000` | stats-proportion-interval | intervals | A | 9 | 9, 9, 9 |
| `20440316-073000` | stats-proportion-interval | intervals | B | 8 | 8, 8, 8 |
| `20440322-201000` | stats-proportion-interval | intervals | C | 6 | 6, 6, 6 |
| `20440402-123000` | stats-proportion-interval | intervals | D | 5 | 4, 4, 4 |
| `20440411-210500` | stats-proportion-interval | intervals | E | 2 | 3, 3, 3 |

## Planted mistakes a score file did not name (keyword match)

- `20440108-201500` m3: Never says which copy survives or why (ORDER BY loaded_at is in the code only), nor that the same customer and time is not a duplicate test (a minor approach gap). (1 of the gradings)
- `20440108-201500` m4: Follow-up 2 has no 1,105 (DISTINCT * was never run) and doesn't say when DISTINCT * would be enough (a minor gap). (2 of the gradings)
- `20440117-201500` m3: Treats the $400,000 loss cap as met because the new bands add $362,000 of profit; D's expected default losses alone are $450,000 a month. (1 of the gradings)
- `20440122-184500` m4: The fresh batch of 200 comes with no count of failures (about 20 at a 10% rate). (1 of the gradings)
- `20440126-213000` m2: Ignores the recipe and prints only default losses for D to F, with no profit per loan or break-even. (1 of the gradings)
- `20440126-213000` m4: Goes straight to lowering the threshold with nothing checked about the rise. (2 of the gradings)
