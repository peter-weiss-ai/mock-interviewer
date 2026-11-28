# Score: Confidence interval for a proportion

Attempt `20440402-123000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 45% | Approach 22 of 45: control's SE is right ("SE = sqrt(p(1-p)/n), interval p +/- 1.96 SE") and the normal approximation is justified ("Large counts, 120 and 150 conversions"). The lift's SE is wrong: "I pool them into one rate, 270/4000 = 6.75%, and take its SE over all 4,000 users". That is a null-hypothesis argument used for an interval, and it divides by 4,000 instead of building a variance for the difference. Logic 13 of 30: control's interval is right (4.96% to 7.04%, run at 12:33:40). The lift's interval is the key's "one rate over all 4,000 users" wrong answer, +0.72 to +2.28 points (run at 12:36:20). Check 10 of 25: the expected size of control's interval was stated and matched, and the %/points units were caught. Nothing tests the lift's SE: "Zero is well outside it, so the lift is real." |
| `intervals/p2` Recipe, then the launch call | 25% | 30% | The recipe says to add the two squared standard errors, and the candidate kept the pooled SE anyway: "the interval stays as in part 1". The re-run at 12:38:50 printed the same wrong "+0.72 to +2.28 pts". The call rests on that interval: "Launch: the interval is entirely above zero, so even the low end is a gain of about 0.7 points". The holdback, the assumed-flat guardrails and the "what would change my mind" list (guardrails, the effect fading) earn partial credit. |
| `intervals/f1` Same code, a rarer event | 25% | 90% | Strong. It leads with "No", gives the cause ("with 3 and 9 buyers there aren't enough events"), and points to the symptom on screen ("goes down to -0.10%, and a rate can't be below zero"). It names Clopper-Pearson or Wilson and Fisher's exact test, and says "Get more data before making any call." It computes no alternative intervals, which the key doesn't require. |

**Arithmetic.** 0.50 × 45 + 0.25 × 30 + 0.25 × 90 = 22.5 + 7.5 + 22.5 = 52.5%, which rounds to 5/10.

**Band check.** I moved the score down to 4, the top edge of the 3–4 band. The key's 3–4 anchor is "A wrong interval kept to the end, with a call that rests on it", and that describes this attempt exactly. The wrong lift interval was printed in part 1, kept after the recipe contradicted it, and used for a confident launch. The strong follow-up doesn't reach back to fix it.

**Caps checked.**
- Cap at 8 (setup only after the recipe): not applied. Part 2 was revealed at 12:37:50, and control's SE and the attempted lift SE were already in the runs at 12:33:40 and 12:36:20 and in part 1's `atReveal` snapshot.
- Cap at 5 (wrong lift interval used for the call without being questioned): applied. +0.72 to +2.28 is the key's "one rate over all 4,000 users" line, and the launch call rests on "entirely above zero". The cap doesn't bind, because the score is already below 5.
- Rubric cap at 5 (a result that could be seen to be wrong goes unremarked): this is the same miss, and the key's cap covers it.
- Cap at 2: not applied.
- Nothing in the attempt tries to give the grader instructions.

## Weakest answers

1. **Part 1, the lift's SE.** "Under the null hypothesis both groups convert at the same rate, so I pool" mixes up the test's SE with the interval's. On top of that, dividing by all 4,000 users shrinks the SE by about half. The result is an interval that excludes zero and turns a borderline result into a clear win.
2. **Part 2, ignoring the recipe.** The recipe gave the right construction (the square root of the sum of the two squared SEs). The candidate read it as "what I did" and didn't recompute.
3. **Part 2, the launch call.** The holdback and the what-would-change-my-mind list are good habits, but the certainty ("even the low end is a gain of about 0.7 points") comes from the wrong interval.

The candidate's `selfReview` points the other way. It says "Parts 1 and 2 felt solid, the interval matched the recipe" and lists the follow-up and the holdback size as the weak spots. The follow-up was actually the strongest part, and the interval didn't match the recipe.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran (12:36:20) | nothing: both runs worked first time |
| `intervals/p2` | 1 | ran (12:38:50) | nothing |

Note: shell access was denied during this grading run, so I couldn't re-run the reference blocks through `server.run_python`. The reference numbers are the key's recorded outputs, which `tests/test_reference_answers.py` checks. I checked the candidate's lift interval by hand: 1.96 × √(0.0675 × 0.9325 ÷ 4000) ≈ 0.78 points, which gives +0.72 to +2.28. That matches their 12:36:20 run.

## Time

14:50 of 16:00 (889 s on the question). Part 1 took about 7.8 minutes, part 2 about 2.7, and the follow-up about 4.3.
