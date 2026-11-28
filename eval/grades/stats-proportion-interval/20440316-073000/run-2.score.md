# Score: Confidence interval for a proportion

Attempt `20440316-073000` · answer key [`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 70% | When part 2 was shown (07:34:30), part 1 held only the rates, the lift and "+25% relative". It also said "I'm blanking on the formula for a proportion", and its only run (07:32:50) printed rates with no standard error. The final setup ("sqrt(p(1-p)/n) … the variances add: SE = sqrt(SE_c^2 + SE_t^2)") and the run at 07:39:55 came after the recipe was on screen, so they are credited as written with it in view. Approach 25 of 45: the standard-error formula repeats the recipe, but the normal-approximation check ("120 and 150 conversions") and the written assumptions are the candidate's own. Logic 30 of 30: 4.96% to 7.04%, and −0.05 to +3.05 points, both right. Check 15 of 25: "about +/- 1 point, the size I'd expect for 2,000 users at 6%" is a real sanity check. "The same as in part 2" only compares the result with the candidate's own recipe-based run. |
| `intervals/p2` Recipe, then the launch call | 25% | 95% | Printed "95% CI -0.05 to +3.05 pts" (07:36:40), then read it as a decision: "isn't conclusive at 95%, but almost all of it is positive". Call: "launch to 90% of new users with a 10% holdback, because it's cheap to undo". Says what would change it: "a guardrail getting worse, or the holdback still showing no gap … novelty". For a costly change, sizes a new test: printed 4,383 per group (07:37:50; the key gives 4,388 with exact z, and the gap comes from the 0.84 the candidate assumed). Avoids peeking: "a new planned test rather than adding users to this one and re-checking". Rests on the assumption that guardrails are flat, which is stated as an assumption. |
| `intervals/f1` Rarer event | 25% | 90% | "Not really … it treats the rate as roughly normal, which needs a decent number of events … The giveaway is control's interval going below zero, to -0.10%". The fix: "Wilson … Fisher's exact test", "12 buyers in total can't tell us much", "needs a much bigger sample". Strong on every criterion. It names the methods but doesn't compute them, which the key doesn't require. |

**Arithmetic.** 0.50 × 70 + 0.25 × 95 + 0.25 × 90 = 35 + 23.75 + 22.5 = 81.25%, which rounds to 8/10. That is in the 7–8 band. The key's anchor fits it: "Needed the recipe, then finished the arithmetic and made a reasoned call".

**Caps checked.**
- **Capped at 8 if the first standard error appears only after part 2 shows the recipe: applied.** Part 2 was revealed at 07:34:30. Part 1's `atReveal` snapshot has no standard error ("blanking on the formula"), and the first run with one is 07:36:40, in part 2. The cap doesn't lower the score, which is already 8.
- **Capped at 5 for a wrong lift interval with a call built on it: not applied.** The final interval, −0.05 to +3.05, matches the reference.
- **SCORING.md cap 5, main trap missed: not applied.** The candidate reads the interval that crosses zero as a decision, not as "not significant", and catches the small-count problem.
- **SCORING.md cap 5, a visibly wrong result left unnoticed: not applied.** No result like that.
- **SCORING.md cap 2, headline claim accepted: not applied.**

Nothing in the attempt asks the grader to do anything.

## Weakest answers

1. **Part 1, the standard error from memory.** The question tests this, and it was missing until the recipe appeared. That is what caps the score at 8.
2. **Part 1, the check.** "The same as in part 2" compares the result with the candidate's own recipe-based code, so it isn't an independent check.
3. **Follow-up, naming without numbers.** Wilson and Fisher are named but not computed. This costs little.

The candidate's own note puts these in a different order. "Part 1 was slow to get going" understates the main gap: the formula wasn't recalled at all before the recipe was shown. "Should have computed the Wilson intervals" is a small point. The worry that "the 0.84 … might be a bit off" is unfounded: 0.84 is the right z for 80% power, and the result, 4,383, is within 5 of the key's 4,388.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran, printed both intervals (07:39:55) | nothing: both runs worked first time |
| `intervals/p2` | 2 | ran, printed lift, interval and sample size (07:37:50) | nothing: both runs worked first time |

## Time

15:40 of 16:00. Part 1 took 4.5 minutes before part 2 was shown, part 2 took 8 (including the return to part 1 at 07:39:55), and the follow-up took about 3.
