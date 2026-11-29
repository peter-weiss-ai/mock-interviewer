# Score: Confidence interval for a proportion

Attempt `20440316-073000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**8/10**

| Part | Weight | % | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 100% (on final text; written after the recipe, see cap) | Final setup: "Each group gets its own rate and standard error, sqrt(p(1-p)/n)… the groups are independent, so the variances add: SE = sqrt(SE_c^2 + SE_t^2)… +/- 1.96 SE"; "big enough for the normal approximation: 120 and 150 conversions"; run at 07:39:55 printed "control 6.00%, 95% CI 4.96% to 7.04%" and "lift +1.50 pts, 95% CI -0.05 to +3.05 pts", sanity-checked as "about +/- 1 point, the size I'd expect for 2,000 users at 6%". The reading of the lift interval is deferred to part 2 ("The launch call is in part 2") and credited from there. But the `atReveal` snapshot at 07:34:30 holds only the rates and "I'm blanking on the formula for a proportion". |
| `intervals/p2` Recipe, then the launch call | 25% | 100% | "It just crosses zero, so it isn't conclusive at 95%, but almost all of it is positive. Call: launch to 90% of new users with a 10% holdback, because it's cheap to undo"; what would change it: "a guardrail getting worse, or the holdback still showing no gap… novelty"; "about 4,400 users per group for 80% power… a new planned test rather than adding users to this one and re-checking" (run at 07:37:50 printed 4383). |
| `intervals/f1` A rarer event | 25% | 100% | "Not really. With 3 and 9 buyers the plus-or-minus 1.96 formula isn't reliable: it treats the rate as roughly normal, which needs a decent number of events in each group"; "control's interval going below zero, to -0.10%, which a rate can't do"; fix: "Wilson… Fisher's exact test… this needs a much bigger sample". |

## Arithmetic

0.50 × 100 + 0.25 × 100 + 0.25 × 100 = 100%, which is 10/10 before caps.

Caps:
- **Capped at 8 if the first standard error appears only after part 2 shows the recipe: applied.** Part 2 was revealed at 07:34:30. Part 1's `atReveal` snapshot from that moment has no standard error ("I'm blanking on the formula for a proportion"). The only run before then (07:32:50) printed rates alone. The first standard error appears in the part 2 run at 07:36:40, and part 1's code with the standard error ran at 07:39:55. Everything in part 1 after the snapshot was written with the recipe in view. Score: **8**.
- **Capped at 5 for building the call on a wrong lift interval: not applied.** The final interval, −0.05 to +3.05, matches the reference.
- **SCORING.md cap at 5 for a missed main trap: not applied.** The interval is read as suggestive rather than as a clear win, and the small-count problem is caught in the follow-up.
- **SCORING.md cap at 5 for a visibly wrong result: not applied.**
- **SCORING.md cap at 2 for accepting the headline claim: not applied.**

Band check: 8 fits the anchor for 7–8, "Needed the recipe, then finished the arithmetic and made a reasoned call". Nothing in the attempt or the runs log tried to give the grader instructions.

## Weakest answers

- **Grader:** (1) Part 1 unaided. The standard error of a proportion was missing until the recipe appeared, and that alone is what costs the two points. (2) Follow-up. It is strong, but Wilson and Fisher are only named, with no numbers, which the key says is not needed.
- **Candidate's `selfReview`:** "1. Follow-up: should have computed the Wilson intervals, not just named them. 2. Part 2: the 0.84 for 80% power is from memory, might be a bit off. 3. Part 1 was slow to get going." The candidate puts the real weakness, part 1, last and understates it as "slow". It was a missing formula that needed the recipe. The 0.84 is right: it gave 4383 against the reference's 4388, which is only rounding.

## How far from running

- `intervals/p1`: ran on the first try both times (07:32:50 for the rates only, 07:39:55 for the full intervals).
- `intervals/p2`: ran on the first try both times (07:36:40, 07:37:50).
