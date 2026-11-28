# Score: Confidence interval for a proportion

Attempt `20440322-201000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 6/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 40% | Setup 20 of 45: control's standard error is set up correctly and unaided ("sqrt(p(1-p)/n), so control's interval is 6% +/- 1.96 x SE"), and the normal approximation gets a justification ("n = 2,000 per group is big enough"), though it isn't framed as an event count. The lift's standard error is wrong, and the reason given for it is wrong too: "I'll use control's standard error, since control is the baseline". Logic 12 of 30: control's interval of 4.96 to 7.04 is right, but the lift's "0.46 to 2.54 points" is the key's "control's standard error only" wrong answer. Check 8 of 25: control's interval was checked against "roughly a point either side of 6%" and read from the 20:15:20 run. The lift interval wasn't checked at all, and the candidate built a launch on it: "The whole interval is above zero, so the lift is significant at 95%, and I'd launch". |
| `intervals/p2` Recipe, then the launch call (calculator) | 25% | 85% | The candidate spotted and named the part 1 error: "In part 1 I used only control's SE, which leaves out treatment's noise, so my interval was too narrow". They ran the right setup at 20:18:50 and printed "se 0.793" and "95% CI -0.05 to 3.05 pts". The call leads with a decision and ties it to the cost of being wrong: "don't launch yet; run a new test about twice this size … I'd rather know before changing checkout for every new user". It also says what would change it: "if the bigger test still straddles zero, I'd drop the change; if it clears zero with the guardrails flat, launch". Asking for a new test rather than topping up this one avoids peeking, but peeking is never named. "About twice this size" has no calculation behind it, and the candidate says so in the self-review. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 70% | The answer leads with the right call ("Not as they stand") and the right reason: "With only 3 and 9 buyers, the normal approximation … is shaky". It also gives a fix: "get a lot more users … use an exact method for counts this small". It misses the symptom on the screen, control's interval going below zero (−0.10%), which a rate can't do. It names no method. "The lift interval includes zero, so … this doesn't show that gift card buying went up" reads the output it has just said not to trust. |

**Arithmetic.** 0.50 × 40 + 0.25 × 85 + 0.25 × 70 = 20 + 21.25 + 17.5 = 58.75%, which rounds to 6/10. That is in the
5–6 band. The key's anchor for that band, "one of the wrong intervals noticed and fixed late", describes this attempt
exactly, so the score stays at 6.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe.* Not applied. Control's
  standard error is in part 1's `atReveal` snapshot (taken at the part 2 reveal, 20:17:30) and in the 20:15:20 run,
  both before the recipe appeared. The right standard error for the lift came only after the recipe, and that is
  already reflected in the part 1 percentage. The cap would not lower a 6 anyway.
- *Capped at 5 if the final lift interval is a wrong one and the launch call is built on it.* Not applied. The final
  interval (−0.05 to 3.05) is right, and the candidate withdrew the part 1 launch call explicitly.
- *SCORING.md cap at 5 for a main trap missed and never noticed.* Not applied: the trap was noticed in part 2.
- *SCORING.md cap at 5 for a visibly wrong result left unremarked.* Not applied.
- *SCORING.md cap at 2 for accepting the headline claim.* Not applied: the final call doesn't treat the lift as proven.
- Nothing in the attempt or the runs log contained instructions to the grader.

## Weakest answers

1. **Part 1, the lift's standard error.** The candidate used control's standard error alone, gave a wrong reason for
   it ("control is the baseline"), read the too-narrow interval as "significant at 95%", and called a launch on it.
   It took the recipe to correct this.
2. **Follow-up, the on-screen symptom.** The candidate didn't point out that control's interval goes below zero,
   which is the clearest evidence that the formula is breaking down. They also gave no small-count method by name
   (for example Wilson or an exact interval), and they read the lift interval they had just called untrustworthy.
3. **Part 2, the size of the new test.** "About twice this size" was asserted rather than worked out, and peeking
   was never named as the reason for running a new test instead of extending this one.

The candidate's own self-review lists the same three, in the same order of importance: "used only control's SE for
the lift … called a launch on it", "should have said which exact method", and "'about twice the size' was a guess".
They also missed the negative lower bound in the follow-up, which the self-review doesn't mention.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran (20:15:20) | nothing: it ran the first time. The error was in the setup, not the syntax |
| `intervals/p2` | 1 | ran (20:18:50) | nothing: it ran the first time |

## Time

14:20 of 16:00, not counting a 4:30 pause. Part 1 took about 7.5 minutes, part 2 about 3.5 minutes (after removing
the pause), and the follow-up about 3 minutes.
