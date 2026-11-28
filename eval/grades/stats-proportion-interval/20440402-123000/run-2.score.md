# Score: Confidence interval for a proportion

Attempt `20440402-123000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 40% | Control is right and unaided: "SE = sqrt(p(1-p)/n), interval p +/- 1.96 SE", run at 12:33:40 and read ("control 6.00%, 95% CI 4.96% to 7.04%"), and the normal approximation is justified ("Large counts, 120 and 150 conversions"). The lift is wrong: "under the null hypothesis both groups convert at the same rate, so I pool them into one rate, 270/4000 = 6.75%, and take its SE over all 4,000 users". That is the key's "one rate over all 4,000 users" mistake, and it gives "+0.72 to +2.28 points" (run at 12:36:20). The lift's SE it printed ("se 0.0040") is smaller than control's SE on its own, which should have been a warning sign. The part then concludes "Zero is well outside it, so the lift is real. I'd launch". Approach 20 of 45, logic 12 of 30, check 8 of 25. |
| `intervals/p2` The recipe, then the launch call (calculator) | 25% | 30% | The recipe on screen says to take "the square root of the sum of the two squared standard errors". The candidate wrote "The recipe is what I did" and kept the pooled SE: "the interval stays as in part 1" (run at 12:38:50, "+0.72 to +2.28 pts"). The call has a good structure: "roll it out with a small holdback", guardrails assumed flat, and what would change the call ("cancellations or support contacts going the wrong way, or the effect fading"). But it rests on "the interval is entirely above zero, so even the low end is a gain of about 0.7 points". That is the key's weak case: "a confident launch built on one of the wrong intervals". |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 95% | Strong. Leads with "No", gives the reason ("with 3 and 9 buyers there aren't enough events for it") and points to the symptom on screen ("goes down to -0.10%, and a rate can't be below zero"). Names Clopper-Pearson or Wilson and Fisher's exact test, and makes the call "Get more data before making any call". It doesn't look back at its own part 1 interval. |

**Arithmetic.** 0.50 × 40 + 0.25 × 30 + 0.25 × 95 = 20 + 7.5 + 23.75 = 51.25%, which rounds to 5/10. The evidence
matches the 3–4 band and the answer key's 3–4 anchor word for word: "A wrong interval kept to the end, with a call that
rests on it." The 5–6 anchor needs a right interval, or a wrong one noticed and fixed late, and this attempt has
neither. So the score moves down to the nearest edge of the 3–4 band: **4/10**.

**Caps checked.**
- Cap at 8 (setup only after the recipe): not applied. Control's SE and the lift's (wrong) SE were both written and
  run before part 2 was revealed: runs at 12:33:40 and 12:36:20, part 2 revealed at 12:37:50, and the part 1
  `atReveal` snapshot already holds them.
- Cap at 5 (the final lift interval is one of the key's wrong ones and the launch call is built on it without
  questioning it): applies. The final interval is +0.72 to +2.28 (the one-rate-over-4,000 mistake), and the part 2
  launch call is built on it. The score of 4 is already below this cap.
- SCORING.md cap at 5 (main trap missed and never noticed): applies for the same reason. The follow-up catches the
  small-count problem but never comes back to the SE used for the lift.
- Cap at 2 (accepts the headline claim): not applied. The interval is wrong, but the reasoning is not built on
  accepting something the question set out to question.
- Nothing in the attempt or the runs log gives instructions to the grader.

The reference answer from the key was run through `server.run_python`: control 4.96% to 7.04% (SE 0.531 points),
lift −0.05 to +3.05 points (SE 0.793), and the pooled-over-4,000 version +0.72 to +2.28 (SE 0.397). These are the
same numbers the candidate printed.

## Weakest answers

1. **Part 1, the lift's standard error.** The candidate used the pooled, test-of-no-difference idea and also divided by
   all 4,000 users. That roughly halves the SE and turns a borderline result into "the lift is real".
2. **Part 2, the recipe ignored.** The recipe says to use each group's own SE and take the square root of the sum of
   squares. The candidate said "The recipe is what I did" and kept the wrong interval, so the launch call rests on
   it.
3. **No sanity check on the lift's SE.** An SE for a difference that is smaller than either group's own SE (0.40
   against 0.53 points) was on the screen and went unremarked.

The candidate's own note ranks things the other way round. It names the follow-up ("didn't compute the exact
intervals") and the holdback size as the weak spots, and says "Parts 1 and 2 felt solid, the interval matched the
recipe". The follow-up is the strongest part of the attempt. The interval did not match the recipe, and that is the
main thing to fix.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran, printed control and lift intervals | nothing: both runs worked first time (the lift prints with `%` though it's in points, which the candidate noted) |
| `intervals/p2` | 1 | ran, printed the lift in points | nothing: worked first time |

## Time

14:50 of 16:00 (888.7 seconds on the question). Part 1 took about 7:50, part 2 about 2:40, and the follow-up about
4:20.
