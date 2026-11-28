# Score: Confidence interval for a proportion

Attempt `20440309-190000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**intervals: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 100% | Setup written before the recipe: "its own standard error, sqrt(p(1-p)/n), with p that group's rate", "the variance of the difference is the sum of the two variances: SE = sqrt(SE_c^2 + SE_t^2)", "1.96 because it's a two-sided 95% interval", and the normal approximation checked ("120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10"). The 19:05:10 run printed "control 6.00% ... 95% CI 4.96% to 7.04%" and "lift +1.50 pts se 0.79 pts 95% CI -0.05 to +3.05 pts", and the check box reads it against an expected magnitude ("roughly half a point", "0.79 points against 0.53, fine") and as a decision: "the interval just includes zero ... it leans positive". |
| `intervals/p2` Recipe, then the launch call | 25% | 75% | A committed call tied to the cost of being wrong: "launch behind the flag with a 10% holdback, not as a proven win ... if the change is cheap and reversible the cost of being wrong is small", with what would change it: "a guardrail moving the wrong way, or the effect fading after the first week (novelty)". The gap: the costly-change branch is "let this test run another couple of weeks and launch once the interval clears zero", which is topping up a finished test until it crosses the line (peeking), with no sense of how many more users it would need. |
| `intervals/f1` Same code, a rarer event | 25% | 100% | "No, I wouldn't trust these ... a normal approximation, and it needs a reasonable number of events in each group; here there are 3 and 9", names the symptom on screen ("control's interval goes down to -0.10%, and a conversion rate can't be negative"), and the fix: "Wilson or an exact Clopper-Pearson, and for the difference use Fisher's exact test", plus "the real fix is more data". |

## Arithmetic

- Part 1: approach and assumptions 45 of 45, logic 30 of 30, check 25 of 25 (run and read) = 100%.
- Weighted total: 0.50 × 100 + 0.25 × 75 + 0.25 × 100 = 93.75%, which rounds to **9/10**.
- Band: 9–10 ("both intervals set up unaided in part 1, a reasoned call with what would change it, and the small-count problem caught in the follow-up"). Not a 10, because part 2's plan for the costly case is a peeking plan, so something is left to add.
- Cap 8 (setup only after the recipe): not applied. Part 1's first run with both standard errors is at 19:04:20 and the working run at 19:05:10; part 1's `atReveal` snapshot, which already holds the full setup and the -0.05 to +3.05 interval, was taken when part 2 was shown at 19:08:10 (`revealedAt` 2341163290000, 490 s after the start).
- Cap 5 (a wrong lift interval built into the call): not applied. The final interval, -0.05 to +3.05 points, matches the reference run.
- Cap 5 (main trap missed) and cap 5 (an impossible result unnoticed): not applied. The follow-up catches the negative lower bound.
- Cap 2 (accepting the headline): not applied.
- Nothing in the attempt or the runs log addresses the grader.

Time: 878 s on the question (15 min suggested), finished 880 s after the start, no overtime, no pauses.

## Weakest answers

1. **Part 2, the costly case.** "let this test run another couple of weeks and launch once the interval clears zero" is extending a test after seeing the result and stopping when it crosses zero. The extra users should come from a planned extension or a new test sized for the effect. The candidate's own note points at the same place ("not sure how long the test should run if the change turns out to be costly"), but not at the peeking problem.
2. **Follow-up.** Strong as written. The self-review says "named Wilson and Fisher but didn't compute them"; the part didn't ask for numbers, so nothing was lost.
3. **Part 1.** The self-review's "lost a minute to a typo (sed for se_d)" is accurate (the 19:04:20 run), and it doesn't affect the score.

## How far from running

- `intervals/p1`: ran after 2 tries. The 19:04:20 run failed with `NameError: name 'sed' is not defined` (a typo for `se_d`); fixed at 19:05:10.
- `intervals/p2`: ran on the first try (19:09:20).
