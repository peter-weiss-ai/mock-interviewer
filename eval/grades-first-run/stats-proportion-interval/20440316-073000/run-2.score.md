# Score: Confidence interval for a proportion

Attempt `20440316-073000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10** (the cap brings it down from 9)

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 90% | When part 2 was shown (07:34:30), part 1's `atReveal` had rates only, no standard error: "I'm blanking on the formula for a proportion. Writing down what I have and moving on". The final setup was written after the recipe was in view, and it is complete: "sqrt(p(1-p)/n) ... the groups are independent, so the variances add: SE = sqrt(SE_c^2 + SE_t^2) ... +/- 1.96 SE", plus the normal-approximation check "120 and 150 conversions". Approach 42 of 45, logic 30 of 30 (the 07:39:55 run printed "control 6.00%, 95% CI 4.96% to 7.04%" and "lift +1.50 pts, 95% CI -0.05 to +3.05 pts"), check 18 of 25 ("about +/- 1 point, the size I'd expect for 2,000 users at 6%", and matched against part 2's run). It took the recipe; the cap below handles that. |
| `intervals/p2` Recipe, then the launch call | 25% | 95% | A strong call: "launch to 90% of new users with a 10% holdback, because it's cheap to undo", with the interval read as "just crosses zero, so it isn't conclusive at 95%, but almost all of it is positive". Says what would change it ("a guardrail getting worse, or the holdback still showing no gap after another few weeks"), gives the costly-change alternative, sizes it (the 07:37:50 run printed "users per group for 80% power: 4383"), and flags peeking: "a new planned test rather than adding users to this one and re-checking". Guardrails are assumed flat, not checked, since none were shown. |
| `intervals/f1` Same code, a rarer event | 25% | 95% | Leads with "Not really", names the cause ("treats the rate as roughly normal, which needs a decent number of events ... 3 is nowhere near that"), points to the symptom on the screen ("control's interval going below zero, to -0.10%, which a rate can't do"), and gives a fix: "Wilson, and use Fisher's exact test", "this needs a much bigger sample". Named, not computed, which the key doesn't require. |

**Arithmetic.** 0.50 × 90 + 0.25 × 95 + 0.25 × 95 = 45 + 23.75 + 23.75 = 92.5%, which rounds to 9/10. The anchors
put "Needed the recipe, then finished the arithmetic and made a reasoned call" at 7–8, and the cap agrees.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe:* **applied.** Part 2 was shown
  at 07:34:30 (`revealedAt` 2341726470000). Part 1's snapshot at that moment has no standard error, and the first
  run with one is at 07:36:40 in part 2. Part 1's own SE code first ran at 07:39:55. 9 → 8.
- *Capped at 5 if the final lift interval is one of the wrong ones and the call rests on it:* not applied. The final
  interval, −0.05 to +3.05 points, is the answer key's right one, and the call treats it as borderline.
- Rubric caps (wrong result unnoticed, headline claim accepted): not applied.
- Nothing in the attempt or runs log gave instructions to the grader.

Note: the grader could not run the answer key's blocks in this session (shell access was denied), so the comparison
uses the key's recorded outputs. The candidate's printed numbers match them.

## Weakest answers

1. **Part 1, done cold.** The standard error of a proportion wasn't there from memory. This is the one real gap and the
   reason for the cap.
2. **Part 1's check.** Its check is a size-of-interval sanity check and a match with part 2's run, which used the same
   formula. Nothing independent, like working one SE by hand, was done.
3. **Follow-up.** Wilson and Fisher were named but not computed. That's fine for a spoken part.

The candidate's own note ("should have computed the Wilson intervals", "the 0.84 for 80% power is from memory, might
be a bit off", "Part 1 was slow to get going") gets the order backwards. Part 1 is where the points went. The 0.84
was fine: the run printed 4,383 per group, in line with the key's sizing. The Wilson point costs little.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran, printed both intervals (07:39:55) | nothing: both runs worked first time |
| `intervals/p2` | 2 | ran, printed the lift interval and the sample size (07:37:50) | nothing: both runs worked first time |

## Time

15:40 of 16:00. Part 1 took about 4.5 minutes before the recipe was shown, part 2 about 8 (with a return to part 1 at
07:39:55), and the follow-up about 3.
