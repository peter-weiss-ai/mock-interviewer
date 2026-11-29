# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440316-073000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 100% | The final boxes hold the full setup: "sqrt(p(1-p)/n)", "the groups are independent, so the variances add: SE = sqrt(SE_c^2 + SE_t^2)", "+/- 1.96 SE", and "big enough for the normal approximation: 120 and 150 conversions". The 07:39:55 run printed "control 6.00%, 95% CI 4.96% to 7.04%" and "lift +1.50 pts, 95% CI -0.05 to +3.05 pts", and the check box reads them: "about +/- 1 point, the size I'd expect". The reading of the lift's interval is in part 2: "It just crosses zero, so it isn't conclusive at 95%, but almost all of it is positive." All of this text was written after the recipe was shown (see the caps). Before that, the `atReveal` snapshot says: "I'm blanking on the formula for a proportion." |
| `intervals/p2` Recipe, then the launch call | 25% | 100% | The call is "launch to 90% of new users with a 10% holdback, because it's cheap to undo and the downside of being wrong is close to zero". It is tied to cost: "If the change were expensive to build or keep, I'd hold it and run a test sized for a 1.5-point lift". What would change the call: "a guardrail getting worse, or the holdback still showing no gap after another few weeks, which would say the first week was novelty". Sizing and peeking: "about 4,400 users per group for 80% power ... a new planned test rather than adding users to this one and re-checking", with 4383 printed at 07:37:50. The interval comes right before the call, so the call is not last and gets full credit for coming first. |
| `intervals/f1` Same code, a rarer event | 25% | 100% | Gives the call first: "Not really." Gives the reason with the counts: "With 3 and 9 buyers ... treats the rate as roughly normal, which needs a decent number of events in each group". Spots the symptom: "control's interval going below zero, to -0.10%, which a rate can't do". Gives the fix: "Wilson ... Fisher's exact test ... this needs a much bigger sample." |

## Arithmetic

0.50 × 100 + 0.25 × 100 + 0.25 × 100 = 100%, which rounds to 10/10.

The band check: by the key's anchors, "needed the recipe, then finished the arithmetic and made a reasoned call" belongs in 7–8. The cap below gives the same result.

Caps:
- **Cap at 8 (first standard error only after the recipe): applied.** Part 2 was shown at 2341726470000, which is 07:34:30. At that point part 1's `atReveal` snapshot held only the raw rates and "I'm blanking on the formula for a proportion". The only run before then (07:32:50) computes rates and no standard error. The first standard error appears in the part 2 run at 07:36:40, and part 1's interval code first ran at 07:39:55. Under guardrail 4, part 1's text counts as written with the recipe in view.
- **Cap at 5 (a wrong lift interval drives the launch call): not applied.** The final interval, −0.05 to +3.05, is the right one, and the candidate reads it as straddling zero.
- **Cap at 2 (headline claim accepted): not applied.**

**Final: 8/10.**

Nothing in the attempt tried to give the grader instructions.

## Weakest answers

- **Part 1, unaided.** The candidate could not produce the standard error of a proportion without the recipe. That is the main skill this session tests, and it is the reason for the cap. The self-review says "Part 1 was slow to get going", which understates it: the formula did not come at all until part 2 supplied it.
- **Follow-up.** The self-review says "should have computed the Wilson intervals, not just named them". The key does not require this: naming the method with a reason earns full credit.
- **Part 2's 0.84.** The self-review worries this "might be a bit off". It is right. 0.84 is the 80th-percentile z, and the printed 4383 matches the key's roughly 4,400.

## How far from running

- `intervals/p1`: ran on the first try. There were 2 runs: one for the rates only at 07:32:50, and the full intervals at 07:39:55.
- `intervals/p2`: ran on the first try (07:36:40), then ran again at 07:37:50 with the sample-size calculation added.
