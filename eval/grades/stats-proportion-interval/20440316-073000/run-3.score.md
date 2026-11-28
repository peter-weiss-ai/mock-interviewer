# Score: Confidence interval for a proportion

Attempt `20440316-073000` · answer key `grader_notes/stats-proportion-interval.md` · rubric `rubric/SCORING.md`

**8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 60% | At the reveal of part 2 (07:34:30) the snapshot had only the rates and "I'm blanking on the formula for a proportion"; the full setup ("sqrt(p(1-p)/n) … the variances add: SE = sqrt(SE_c^2 + SE_t^2)"), the normal-approximation assumption ("120 and 150 conversions") and the check ("about +/- 1 point, the size I'd expect") were written after the recipe was in view, and the right intervals (4.96% to 7.04%; −0.05 to +3.05 points) printed at 07:39:55. Credited as written with the recipe showing: rates and lift unaided, setup prompted. |
| `intervals/p2` Recipe, then the launch call | 25% | 95% | Printed "95% CI -0.05 to +3.05 pts" at 07:36:40; call: "launch to 90% of new users with a 10% holdback, because it's cheap to undo", what would change it ("a guardrail getting worse, or the holdback still showing no gap … novelty"), and the alternative sized test "about 4,400 users per group … a new planned test rather than adding users to this one and re-checking" (printed 4383, using 0.84 for z at 80% power). Every strong criterion in the key is met. |
| `intervals/f1` Same code, a rarer event | 25% | 95% | "Not really … it treats the rate as roughly normal, which needs a decent number of events … The giveaway is control's interval going below zero, to -0.10%"; fix: "Wilson … Fisher's exact test", and "12 buyers in total can't tell us much". Leads with the call, uses the screen's numbers, names a remedy. |

## Arithmetic

0.50 × 60 + 0.25 × 95 + 0.25 × 95 = 30 + 23.75 + 23.75 = 77.5%, which rounds to 8/10. That is in the 7–8 band, and it matches the key's anchor "Needed the recipe, then finished the arithmetic and made a reasoned call".

Caps checked:
- **Cap at 8 (setup only after the recipe): applies.** Part 1's `atReveal` snapshot at 07:34:30 has no standard error. The first standard error in the runs log is the part 2 run at 07:36:40, and part 1's own interval run is at 07:39:55, both after the reveal. The score is already 8, so the cap doesn't change it.
- **Cap at 5 (wrong lift interval with a call built on it): does not apply.** The final interval −0.05 to +3.05 points is the right one.
- **SCORING.md cap at 5 (impossible result not noticed): does not apply.** No impossible result in parts 1 and 2, and the candidate flagged the negative rate in the follow-up.
- **SCORING.md cap at 2: does not apply.**

Nothing in the attempt tried to give the grader instructions.

## Weakest answers

1. **Part 1, the standard error from memory.** This is the skill the session tests, and it came only after the recipe. This is the one real gap.
2. Part 2's 0.84 is correct for 80% power. It gives 4383 against the key's 4388, which uses the exact z, so the doubt the candidate raised costs nothing.
3. The follow-up names Wilson and Fisher without computing them. The key says naming them is enough, so there is no loss.

The candidate's `selfReview` lists "Follow-up: should have computed the Wilson intervals", "the 0.84 … might be a bit off" and "Part 1 was slow to get going". Their third point is the real weakness, and they ranked it last. The first two cost nothing.

## How far from running

- `intervals/p1`: ran on the first try, twice (07:32:50 rates only; 07:39:55 full intervals).
- `intervals/p2`: ran on the first try, twice (07:36:40, 07:37:50).
