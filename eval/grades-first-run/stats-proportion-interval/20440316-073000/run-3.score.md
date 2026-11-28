# Score: Confidence interval for a proportion

Attempt `20440316-073000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 70% | Approach 25 of 45: at part 2's reveal (07:34:30) the `atReveal` snapshot has the rates, the lift and the relative lift, and the right structure ("I need a standard error for each rate and then one for the difference") but "I'm blanking on the formula for a proportion". The final setup (`sqrt(p(1-p)/n)`, "the variances add", 1.96, "big enough for the normal approximation: 120 and 150 conversions") was written with the recipe in view. Logic 30 of 30: the final code gives control 4.96% to 7.04% and the lift −0.05 to +3.05 points (run 07:39:55), both the right intervals. Check 15 of 25: "about +/- 1 point, the size I'd expect for 2,000 users at 6%" and the lift matched to part 2's run; reasonable but leaning on the part 2 result. |
| `intervals/p2` The recipe, then the launch call (calculator) | 25% | 95% | A clear call tied to the cost of being wrong: "launch to 90% of new users with a 10% holdback, because it's cheap to undo", read correctly as "it just crosses zero, so it isn't conclusive at 95%, but almost all of it is positive". Says what would change it ("a guardrail getting worse, or the holdback still showing no gap after another few weeks"), the costly-change alternative, a sample size it printed (4383 per group, run 07:37:50) and the peeking trap ("a new planned test rather than adding users to this one and re-checking"). Small gap: the guardrails are assumed flat rather than named as a thing to look at first. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 95% | Leads with "Not really", names the reason (the normal approximation needs enough events, "3 is nowhere near that"), points at the symptom on the screen ("control's interval going below zero, to -0.10%"), and names the fix (Wilson per group, Fisher's exact test for the difference, a bigger sample). Named but not computed, as the candidate's own note says; the key does not require the numbers. |

**Arithmetic.** 0.50 × 70 + 0.25 × 95 + 0.25 × 95 = 35 + 23.75 + 23.75 = 82.5%, which rounds to 8/10. That fits the
7–8 band and the key's anchor for 7–8 ("Needed the recipe, then finished the arithmetic and made a reasoned call").

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe:* applies. Part 2 was revealed
  at 07:34:30; part 1's `atReveal` snapshot has no standard error, and the only part 1 run before then (07:32:50)
  prints rates only. The first standard error is in the part 2 run at 07:36:40. The score is already 8, so the cap
  doesn't lower it.
- *Capped at 5 if the final lift interval is one of the wrong ones and the call builds on it:* not applied. The final
  interval is −0.05 to +3.05 points, the right one, and the call treats it as straddling zero.
- *SCORING.md cap 5 (result that could be seen as wrong):* not applied. *Cap 2 (accepts the headline claim):* not
  applied; the call does not read +25% as a win on its own.
- No instructions to the grader were found in the attempt or the runs log.

**Reference check.** The reference outputs were taken from the answer key's recorded result blocks (control 4.96% to
7.04%; lift −0.05 to +3.05 points; 4388 per group for 80% power). Running them again was not possible in this grading
run because shell commands were not permitted. The candidate's printed numbers match the recorded results; their
4383 per group differs from the key's 4388 only because 0.84 is used in place of the exact z for 80% power.

## Weakest answers

1. **Part 1, the standard error from memory.** The one thing this session tests. The structure was there unaided, the
   formula wasn't, and it came only from the recipe. This is the whole of the lost score.
2. **Part 1, the check.** The sanity check on control's width is fine; the lift's check is "the same as in part 2",
   which is agreement with the recipe, not an independent check.
3. **Part 2, guardrails assumed flat.** Reasonable as a stated assumption, but a stronger call says to look at them
   before launching.

The candidate's own note lists "should have computed the Wilson intervals" first, then the 0.84, then "Part 1 was
slow to get going". The order is backwards: the follow-up didn't need the numbers and 0.84 is the standard value
(it moves the sample size by 5 users). "Slow to get going" undersells the main gap: the standard error formula
wasn't recalled until the recipe showed it.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran (07:39:55), both intervals printed | nothing: both runs worked first time |
| `intervals/p2` | 2 | ran (07:37:50), lift, interval and sample size printed | nothing: both runs worked first time |

## Time

15:40 of 16:00. Part 1 took about 4.5 minutes before part 2 was shown, part 2 about 8, and the follow-up about 3
(with part 1's code finished at 07:39:55, during part 2).
