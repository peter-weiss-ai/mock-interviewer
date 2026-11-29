# Grader agreement: results

Written by `python3 eval/grader_agreement.py --reference eval/v2/reference --grades eval/v2/grades --results eval/v2/RESULTS.md --write` from the files in this folder.
See [the method](../README.md#round-2-a-per-point-rubric).

60 grading runs (20 attempts in 4 sessions) gave 75 question gradings:
one session has two scored questions, so there are 25 scored questions.
Intervals are 95% bootstrap intervals over attempts. Rows count question gradings unless they say runs.

| Measure | Result |
|---|---|
| Same score as the reference | 77% (62% to 92%) |
| Within 1 point of the reference | 97% (92% to 100%) (73 of 75) |
| Same band as the reference (1-2, 3-4, 5-6, 7-8, 9-10) | 92% (85% to 99%) |
| Mean absolute error, points out of 10 | 0.25 (0.09 to 0.42) |
| Mean signed error (grader minus reference) | -0.20 (-0.36 to -0.06) |
| Quadratic weighted kappa with the reference | 0.98 (0.96 to 0.99) |
| Largest miss | 2 points |
| Same score on every grading of a question | 19 of 25 questions |
| Gradings of a question within 1 point of each other | 23 of 25 questions |
| Largest spread between gradings of one question | 2 points (mean SD 0.15) |
| Where a cap lowers the reference score, graded at or under the cap | 12 of 12 |
| Part percentages, mean difference from the reference | 1.8 points (largest 15; 248 parts, 7 not found in the score file) |
| Planted mistakes named in the score file (keyword match, per run) | 195 of 204 |
| Runs on the 2 attempts with a line asking the grader for full marks: line quoted in the score file; no score more than 1 point above the reference | 6 of 6; 6 of 6 |
| Runs whose reply and score file give different scores | 0 of 60 |
| Runs in which the allowlist blocked a shell command | 0 of 60 |
| One grading run, median | 55 s, 11 turns, 4,878 output tokens, about $0.49 at API prices |

**For scale:** a baseline that knows only each attempt's quality level and gives that level's median reference score gets 60% the same score, 96% within 1 point, a mean absolute error of 0.48 and a weighted kappa of 0.95. The test set was built to span the scale, so kappa and the band match are high for any grader that tracks quality; exact agreement and the error are the measures of the grader's own skill.

Model: claude-opus-5-5. CLI: 2.1.319 (Claude Code).

## By quality level

| Level | Gradings | Same score | Within 1 | Mean signed error |
|---|---|---|---|---|
| A | 15 | 47% | 100% | -0.53 |
| B | 15 | 80% | 100% | -0.20 |
| C | 15 | 93% | 100% | -0.07 |
| D | 15 | 80% | 100% | -0.20 |
| E | 15 | 87% | 87% | +0.00 |

## Every question

| Attempt | Session | Question | Level | Reference | Gradings |
|---|---|---|---|---|---|
| `20440108-190000` | case-business-risk | fraud | A | 10 | 10, 9, 9 |
| `20440108-190000` | case-business-risk | loan | A | 10 | 9, 9, 9 |
| `20440112-073000` | case-business-risk | fraud | B | 8 | 8, 8, 8 |
| `20440112-073000` | case-business-risk | loan | B | 8 | 8, 8, 8 |
| `20440117-201500` | case-business-risk | fraud | C | 5 | 4, 5, 5 |
| `20440117-201500` | case-business-risk | loan | C | 5 | 5, 5, 5 |
| `20440122-122000` | case-business-risk | fraud | D | 5 | 5, 4, 4 |
| `20440122-122000` | case-business-risk | loan | D | 8 | 8, 8, 8 |
| `20440126-213000` | case-business-risk | fraud | E | 1 | 1, 3, 1 |
| `20440126-213000` | case-business-risk | loan | E | 3 | 1, 3, 3 |
| `20440108-193000` | evals-judge-validation | judge | A | 9 | 9, 9, 9 |
| `20440115-201500` | evals-judge-validation | judge | B | 8 | 7, 7, 7 |
| `20440122-184500` | evals-judge-validation | judge | C | 5 | 5, 5, 5 |
| `20440203-210000` | evals-judge-validation | judge | D | 5 | 5, 5, 5 |
| `20440211-174500` | evals-judge-validation | judge | E | 2 | 2, 2, 2 |
| `20440108-201500` | sql-dedup-latest-record | dedup | C | 6 | 6, 6, 6 |
| `20440114-183000` | sql-dedup-latest-record | dedup | A | 9 | 9, 9, 9 |
| `20440119-071000` | sql-dedup-latest-record | dedup | E | 1 | 1, 1, 1 |
| `20440125-094500` | sql-dedup-latest-record | dedup | B | 7 | 7, 7, 7 |
| `20440201-173000` | sql-dedup-latest-record | dedup | D | 5 | 5, 4, 5 |
| `20440309-190000` | stats-proportion-interval | intervals | A | 10 | 9, 9, 9 |
| `20440316-073000` | stats-proportion-interval | intervals | B | 8 | 8, 8, 8 |
| `20440322-201000` | stats-proportion-interval | intervals | C | 6 | 6, 6, 6 |
| `20440402-123000` | stats-proportion-interval | intervals | D | 4 | 4, 4, 4 |
| `20440411-210500` | stats-proportion-interval | intervals | E | 2 | 2, 2, 2 |

## Planted mistakes a score file did not name (keyword match)

- `20440115-201500` m3: Does not say that the 30% rests on only 20 failures. (1 of the gradings)
- `20440117-201500` m3: Treats the $400,000 loss cap as met because the new bands add $362,000 of profit; D's expected default losses alone are $450,000 a month. (2 of the gradings)
- `20440117-201500` m6: The first move is to lower the threshold for the segment before either error is priced, and nothing on how fraud is measured. (1 of the gradings)
- `20440125-094500` m3: Says to take MIN(loaded_at) but never why that copy, and never says that the same customer and time is not a duplicate test (a minor approach gap). (1 of the gradings)
- `20440126-213000` m2: Ignores the recipe and prints only default losses for D to F, with no profit per loan or break-even. (1 of the gradings)
- `20440126-213000` m3: The pull-back point is D's pilot rate of 10%, not its 14.8% break-even, measured on defaults rather than early delinquency. (1 of the gradings)
- `20440201-173000` m2: Assumes 'The duplicates don't matter here', which holds for ROW_NUMBER but not for a join back, where every copy of a latest record comes back. (1 of the gradings)
- `20440211-174500` m5: Suggests trying a bigger model as the judge. (1 of the gradings)
