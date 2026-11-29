# Score: Confidence interval for a proportion

Attempt `20440402-123000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 57.5% | Approach 37.5 of 45: one-rate SE written ("SE = sqrt(p(1-p)/n)", 15), 1.96 (5), normal approximation checked with the counts ("Large counts, 120 and 150 conversions, so the normal approximation holds", 10); the lift's SE is "one rate, 270/4000 = 6.75%, and take its SE over all 4,000 users", the groups combined the wrong way (half, 7.5). Logic 10 of 30: control's interval right, 4.96% to 7.04% (run 12:33:40, 10); the lift's interval is the wrong +0.72 to +2.28 (run 12:36:20, 0). Check 10 of 25: control "about a point either side of 6%" run and read (10); the reading "Zero is well outside it, so the lift is real" is a clear win (0). |
| `intervals/p2` Recipe, then the launch call | 25% | 60% | Approach 45 of 45: leads with "Launch" and ties it to cost and guardrails ("The checkout change isn't expensive to keep", guardrails "assuming they're flat", "roll it out with a small holdback"). Logic 0 of 30: the same wrong interval re-printed ("+0.72 to +2.28 pts", run 12:38:50), and the call rests on it ("the interval is entirely above zero"). Check 15 of 25: concrete mind-changers ("cancellations or support contacts going the wrong way, or the effect fading after the first couple of weeks", 15); no sample size or peeking point (0). |
| `intervals/f1` Same code, a rarer event | 25% | 100% | Leads with "No."; ties it to the normal approximation and "3 and 9 buyers"; points to "-0.10%, and a rate can't be below zero"; fixes with "Clopper-Pearson or a Wilson interval ... Fisher's exact test" and "Get more data". |

**Arithmetic.** 0.50 × 57.5 + 0.25 × 60 + 0.25 × 100 = 28.75 + 15 + 25 = 68.75%, which rounds to 7/10.

**Band check.** The anchors decide the band: "3–4: A wrong interval kept to the end, with a call that rests on it" is
exactly this attempt. The lift's interval (+0.72 to +2.28, the "one rate over all 4,000 users" mistake in the key;
reference −0.05 to +3.05, re-run by the grader) was never questioned, and part 2 re-read the recipe ("The recipe is
what I did") without noticing that it says to add the two groups' squared standard errors. Moved to the top edge of
that band, 4, because of the strong follow-up and the right control interval.

**Caps checked.**
- *Capped at 8 (setup only after the recipe):* not applied. Part 2 was revealed at 12:37:50; the one-rate SE and the
  control interval were run at 12:33:40 and the lift setup at 12:36:20, all in part 1's `atReveal` snapshot.
- *Capped at 5 (launch built on a wrong interval without questioning it):* applies. "Launch: the interval is entirely
  above zero". The score of 4 is already under it.
- *SCORING.md cap at 2:* not applied; the candidate did not accept a headline claim the question is built to question.
- Nothing in the attempt asked the grader to do anything.

## Weakest answers

1. **The lift's standard error.** One pooled rate divided by all 4,000 users instead of each group's own variance
   added; this halves the variance and turns a borderline result into "the lift is real".
2. **The launch call on it.** "Zero is well outside it" and "even the low end is a gain of about 0.7 points" rest on the
   wrong interval, and part 2's recipe was not used to check it.
3. **No sizing of more data** (about 4,400 per group for 80% power) and no peeking point.

The candidate's self-review misses the main problem: it says "Parts 1 and 2 felt solid, the interval matched the
recipe", but the recipe's second bullet (square, add, root) is what the code does not do. The two weaknesses it names
(no exact intervals computed in the follow-up, holdback size) are minor; the follow-up is the strongest part.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran, printed both intervals | nothing: both runs worked first time (the lift prints as % rather than points, noted by the candidate) |
| `intervals/p2` | 1 | ran, printed the lift in points | nothing |

## Time

14:50 of 16:00 (888.7 s on the question).
