# Score: Confidence interval for a proportion

Attempt `20440402-123000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 45% | Approach 20 of 45: control's setup is right ("SE = sqrt(p(1-p)/n), interval p +/- 1.96 SE"), and the normal approximation is justified ("Large counts, 120 and 150 conversions"). But the lift uses the wrong standard error: "under the null hypothesis both groups convert at the same rate, so I pool them into one rate, 270/4000 = 6.75%, and take its SE over all 4,000 users". That mixes up the test's null with an interval around the lift, and it divides by 4,000 instead of building the SE of a difference. Logic 12 of 30: the control interval is right (4.96% to 7.04%, run at 12:33:40); the lift interval is wrong, "+0.72 to +2.28 points" (run at 12:36:20). Check 13 of 25: the control interval was predicted ("about a point either side of 6%") and matched the run; nothing checked the lift's width, and the check box concludes "Zero is well outside it, so the lift is real." |
| `intervals/p2` Recipe, then the launch call | 25% | 30% | The recipe said to take "the square root of the sum of the two squared standard errors", and the candidate wrote "The recipe is what I did… so the interval stays as in part 1". They kept the pooled SE and reprinted "+0.72 to +2.28 pts" (12:38:50). The call has a good structure ("roll it out with a small holdback", and what would change it: "cancellations or support contacts going the wrong way, or the effect fading"). But it rests on the wrong interval: "the interval is entirely above zero, so even the low end is a gain of about 0.7 points". The key lists this as weak: "a confident launch built on one of the wrong intervals". |
| `intervals/f1` Rarer event | 25% | 95% | Strong: "No… with 3 and 9 buyers there aren't enough events for it." The candidate points to the symptom on the screen ("goes down to -0.10%, and a rate can't be below zero"), names Clopper-Pearson or Wilson and Fisher's exact test, and says "Get more data before making any call." No numbers for the exact intervals, which the key doesn't require. |

**Arithmetic.** 0.50 × 45 + 0.25 × 30 + 0.25 × 95 = 22.5 + 7.5 + 23.75 = 53.75%, which rounds to 5/10.

**Band check.** The session's anchor for 3–4 reads "A wrong interval kept to the end, with a call that rests on it."
That describes this attempt: the pooled-rate interval was built in part 1, kept after the recipe in part 2 contradicted
it, and used as the basis for a launch. The follow-up is strong, but it is about a different test, and the candidate
never went back to the main interval. The evidence fits 3–4, so I moved the score to the nearest edge of that band:
**4**.

**Caps checked.**
- *Capped at 8 if the first SE appears only after the recipe:* not applied. Both SEs were run at 12:33:40 and
  12:36:20, before part 2 was revealed at 12:37:50 (`revealedAt` 2343213470000). Part 1's `atReveal` holds the same
  setup.
- *Capped at 5 if the final lift interval is one of the wrong ones and the launch call is built on it without
  questioning it:* applies. "+0.72 to +2.28" is the key's "one rate over all 4,000 users" interval, and the launch call
  rests on "entirely above zero". The score is already below 5, so the cap doesn't change it.
- *SCORING.md cap 5, main trap missed and never noticed:* applies, for the same reason. No further effect.
- *SCORING.md cap 5, a visibly impossible result:* not applied.
- *SCORING.md cap 2, headline claim accepted:* not applied.
- No instructions to the grader were found in the attempt or the runs log.

**Note on guardrail 5.** I couldn't run the reference blocks in this session: shell execution was denied. The
candidate's printed numbers match the key's recorded outputs exactly: control 4.96% to 7.04%, and the "one rate over
all 4,000 users" row at +0.72 to +2.28.

## Weakest answers

1. **Part 1, the lift's standard error.** Pooling into one rate over 4,000 users gives a half-width of about 0.78
   points instead of about 1.55. That turns a borderline result into "the lift is real".
2. **Part 2, ignoring the recipe.** The recipe spelled out the sum of squared SEs, and the candidate said "The recipe is
   what I did" and kept the pooled SE.
3. **Part 2, the launch call.** The structure is good (a holdback, guardrails, what would change the call), but it rests
   on an interval that excludes zero when the right one doesn't.

The candidate's `selfReview` names the follow-up's missing exact numbers and the holdback size. It calls parts 1 and 2
"solid, the interval matched the recipe". That misses the main problem: the interval did not match the recipe, and
that one error drives the score.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran, printed both intervals | nothing: both runs worked first time |
| `intervals/p2` | 1 | ran, printed the lift in points | nothing |

## Time

14:50 of 16:00. Part 1 took about 7:50, part 2 about 2:40 and the follow-up about 4:20.
