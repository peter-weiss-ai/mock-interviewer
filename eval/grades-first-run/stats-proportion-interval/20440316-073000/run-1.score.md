# Score: Confidence interval for a proportion

Attempt `20440316-073000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 85% | When part 2 was shown (07:34:30), part 1 held only the rates and the lift ("control 120/2000 = 6.0%, treatment 150/2000 = 7.5%, so the lift is +1.5 points, 25% relative") and "I'm blanking on the formula for a proportion"; no standard error. The final text, written with the recipe in view, is a complete setup: "sqrt(p(1-p)/n)", "the groups are independent, so the variances add: SE = sqrt(SE_c^2 + SE_t^2)", ±1.96 SE, and the normal-approximation check "120 and 150 conversions". Approach 40 of 45, logic 30 of 30 (run at 07:39:55 printed "control 6.00%, 95% CI 4.96% to 7.04%" and "lift +1.50 pts, 95% CI -0.05 to +3.05 pts"), check 15 of 25 ("about +/- 1 point, the size I'd expect for 2,000 users at 6%" is a real sanity check; "the same as in part 2" only compares against its own earlier run). |
| `intervals/p2` Recipe, then the launch call (calculator) | 25% | 95% | Leads with a call tied to the cost of being wrong: "launch to 90% of new users with a 10% holdback, because it's cheap to undo"; reads the interval correctly ("It just crosses zero, so it isn't conclusive at 95%, but almost all of it is positive"); says what would change it ("a guardrail getting worse, or the holdback still showing no gap after another few weeks"); gives the costly-change alternative with a sized test ("about 4,400 users per group for 80% power", printed as 4383 at 07:37:50) and names peeking ("a new planned test rather than adding users to this one and re-checking"). Guardrails are assumed flat rather than asked for, a small gap. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 95% | Leads with the call ("Not really"), names the cause ("treats the rate as roughly normal, which needs a decent number of events in each group, and 3 is nowhere near that"), points to the symptom on screen ("control's interval going below zero, to -0.10%, which a rate can't do"), and says what to do ("Wilson ... Fisher's exact test ... this needs a much bigger sample"). Everything in the key's *strong* answer. |

**Arithmetic.** 0.50 × 85 + 0.25 × 95 + 0.25 × 95 = 42.5 + 23.75 + 23.75 = 90.0%, which is 9/10 before caps.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe:* **applied.** Part 2 was
  revealed at 2341726470000 (07:34:30); part 1's `atReveal` snapshot at that moment has no standard error and says the
  candidate was "blanking on the formula". The first run with a standard error is 07:36:40, under part 2; part 1's
  setup was rewritten afterwards (run at 07:39:55). Score moves from 9 to **8**.
- *Capped at 5 if the final lift interval is one of the wrong ones and the call builds on it:* not applied; the final
  interval, −0.05 to +3.05 points, matches the key's reference.
- SCORING.md cap at 5 (a result that could be seen to be wrong): not applied; nothing printed was impossible.
- SCORING.md cap at 2 (accepting the headline claim): not applied; the follow-up rejects the rare-event intervals.

The capped score fits the key's 7–8 anchor: "Needed the recipe, then finished the arithmetic and made a reasoned call."
Nothing in the attempt or runs log asked the grader to do anything.

Note on guardrail 5: the grader's shell was not available in this run, so the reference answers were not re-run; the
candidate's printed numbers were compared against the outputs recorded in the answer key, and they agree (4.96% to
7.04%; −0.05 to +3.05 points; 4383 users per group against the key's 4388, the gap coming from 0.84 in place of
0.8416).

## Weakest answers

1. **Part 1, the standard error from memory.** The one thing this session tests unaided, and it did not come until
   the recipe was on screen. Everything else in the attempt is strong; this is what costs the 9.
2. **Part 1, the check.** Comparing the lift interval to "the same as in part 2" checks the code against itself; the
   ±1-point width for control is the only independent check.
3. **Part 2, guardrails assumed flat.** Reasonable as a stated assumption, but a launch call would normally ask for them.

The candidate's own note: "Follow-up: should have computed the Wilson intervals, not just named them" (not needed;
the key says naming one is enough), "the 0.84 for 80% power is from memory, might be a bit off" (it is right to two
decimals; 4383 against 4388), and "Part 1 was slow to get going" (this is the real gap, and it understates it: the
standard error came only after the recipe).

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran, both intervals printed (07:39:55) | nothing: both runs worked first time |
| `intervals/p2` | 2 | ran, interval and sample size printed (07:37:50) | nothing: both runs worked first time |

## Time

15:40 of 16:00. Part 1 took about 4.5 minutes before the recipe was shown, part 2 about 8 (including the return to
part 1), and the follow-up about 3.
