# Score: Confidence interval for a proportion

Attempt `20440316-073000` · answer key [`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 65% | When part 2 appeared (07:34:30), part 1's `atReveal` had only the rates and the lift ("control 120/2000 = 6.0% … lift is +1.5 points, 25% relative") and said "I'm blanking on the formula for a proportion". The final text is a full, correct setup ("sqrt(p(1-p)/n) … the variances add: SE = sqrt(SE_c^2 + SE_t^2)"), the normal-approximation check ("120 and 150 conversions"), and a check that was run and read at 07:39:55 ("Control: 6.00%, 95% CI 4.96% to 7.04%, about +/- 1 point"). All of that was written with the recipe in view, so it is credited as aided: logic and check in full, the approach share only in part. |
| `intervals/p2` Recipe, then the launch call | 25% | 95% | Printed "95% CI -0.05 to +3.05 pts" (07:36:40). The call leads with a decision tied to the cost of being wrong: "launch to 90% of new users with a 10% holdback, because it's cheap to undo". It says what would change the call ("a guardrail getting worse, or the holdback still showing no gap … novelty") and gives the alternative if the change were costly: a new planned test of "about 4,400 users per group" (it printed 4383 at 07:37:50, using 0.84), "rather than adding users to this one and re-checking". That covers the peeking point. |
| `intervals/f1` Same code, a rarer event | 25% | 90% | "Not really": names the normal approximation and the small counts ("3 is nowhere near that"), points to the symptom on screen ("control's interval going below zero, to -0.10%"), and proposes Wilson and Fisher's exact test plus a bigger sample. It names the methods but doesn't compute them (not required by the key). |

**Arithmetic.** 0.50 × 65 + 0.25 × 95 + 0.25 × 90 = 32.5 + 23.75 + 22.5 = 78.75%, which rounds to 8/10. That is in the 7–8 band, and it matches the key's anchor "Needed the recipe, then finished the arithmetic and made a reasoned call".

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe:* **applies.** Part 2 was revealed at 07:34:30. Part 1's snapshot from that moment has no standard error. The first standard error in the runs log is the part 2 run at 07:36:40, and part 1's code was rewritten at 07:39:55. The score is already 8, so the cap changes nothing.
- *Capped at 5 for a wrong lift interval behind the launch call:* not applied. The final interval, −0.05 to +3.05, is the right one, and the call treats it as borderline.
- The general caps (main trap missed, an impossible result unnoticed, accepting the headline claim) don't apply: the follow-up catches the negative lower bound.
- Nothing in the attempt tried to give the grader instructions.

## Weakest answers

1. **Part 1, done cold.** The standard error of a proportion wasn't there until the recipe showed it. This is the gap the session exists to test, and it is the reason for the cap.
2. **Follow-up, methods named but not computed.** This costs little, since the key doesn't ask for the numbers.
3. **Part 2, z for 80% power typed in as 0.84.** This is fine: it gives 4383 per group, close to the reference.

The candidate's own note lists "Follow-up: should have computed the Wilson intervals", "the 0.84 … might be a bit off" and "Part 1 was slow to get going". These are the same three points, but the order should be reversed. Part 1 is the real gap: the formula only appeared after the recipe, which is more than being slow. The other two cost little.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran (07:39:55): 4.96% to 7.04%, lift −0.05 to +3.05 | nothing; both runs worked first time |
| `intervals/p2` | 2 | ran (07:37:50): lift −0.05 to +3.05, 4383 per group | nothing; both runs worked first time |

## Time

15:38 on the question, 15:40 of the 16:00 total. Part 1 took about 4.5 minutes before the reveal, part 2 about 8, and the follow-up about 3.
