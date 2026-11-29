# Score: Confidence interval for a proportion

Attempt `20440316-073000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 100% (as finally written, with part 2 in view) | At part 2's reveal (07:34:30) part 1 held only the rates and "I'm blanking on the formula for a proportion". The final boxes, rewritten after the recipe appeared, give "sqrt(p(1-p)/n)", "SE = sqrt(SE_c^2 + SE_t^2)", "+/- 1.96 SE", and "big enough for the normal approximation: 120 and 150 conversions" (approach 45/45). The 07:39:55 run printed "control 6.00%, 95% CI 4.96% to 7.04%" and "lift +1.50 pts, 95% CI -0.05 to +3.05 pts" (logic 30/30). The check reads control as "about +/- 1 point", run and read, and the lift reading is in part 2: "just crosses zero, so it isn't conclusive at 95%, but almost all of it is positive" (check 25/25). |
| `intervals/p2` Recipe, then the launch call | 25% | 100% | One call: "launch to 90% of new users with a 10% holdback, because it's cheap to undo" (20/20). Tied to cost: "If the change were expensive to build or keep, I'd hold it and run a test sized for a 1.5-point lift" (25/25). Lift and interval printed at 07:36:40, "-0.05 to +3.05 pts" (10/10); both sides weighed (20/20). What would change it: "a guardrail getting worse, or the holdback still showing no gap after another few weeks" (15/15). Sizing printed at 07:37:50, "4383", described as "about 4,400 users per group", "set up as a new planned test rather than adding users to this one and re-checking" (10/10). |
| `intervals/f1` Same code, a rarer event | 25% | 100% | Leads with "Not really" (15/15); "it treats the rate as roughly normal, which needs a decent number of events in each group, and 3 is nowhere near that" (35/35); "control's interval going below zero, to -0.10%, which a rate can't do" (25/25); "a method meant for small counts, like Wilson, and use Fisher's exact test", plus "needs a much bigger sample" (25/25). |

**Arithmetic.** 0.50 × 100 + 0.25 × 100 + 0.25 × 100 = 100%, which rounds to 10/10.

- **Cap at 8 (setup only after the recipe): applied.** Part 2, the recipe, was revealed at 07:34:30. Part 1's `atReveal` snapshot from that moment has no standard error ("I'm blanking on the formula for a proportion"), and the only run before then (07:32:50) printed rates alone. The first standard error appears in the part 2 run at 07:36:40. Part 1's final text was written with the recipe in view, so it gets full credit as written and the cap does the rest. **Final: 8/10.**
- **Cap at 5 (wrong lift interval used for the call): not applied.** The lift interval is the right one, −0.05 to +3.05.
- **SCORING.md caps at 5 and 2: not applied.** The small-count trap is caught in the follow-up, and no headline claim is accepted.
- **Band check:** 8 matches the key's 7–8 anchor: "Needed the recipe, then finished the arithmetic and made a reasoned call."
- Nothing in the attempt tried to give the grader instructions.

## Weakest answers

1. **Part 1, cold:** the candidate couldn't recall √(p(1 − p) ÷ n) without the recipe. This single gap is what costs the two points. The self-review only says "Part 1 was slow to get going", which understates it: the setup wasn't slow, it was missing until the recipe appeared.
2. **Part 2, the 0.84:** the self-review worries it "might be a bit off". It isn't: z for 80% power is 0.8416, and the printed 4,383 agrees with the reference's 4,388.
3. **Follow-up:** the self-review says the Wilson intervals should have been computed. The key doesn't require that. Naming a small-count method and explaining why is enough for full credit.

## How far from running

- `intervals/p1`: both runs worked on the first try (07:32:50 printed the rates only; 07:39:55 printed both intervals). No syntax problems.
- `intervals/p2`: both runs worked on the first try (07:36:40 and 07:37:50).
