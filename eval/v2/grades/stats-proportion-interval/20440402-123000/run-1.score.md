# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440402-123000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**intervals: 4/10**

| Part | Weight | % | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 57.5% | Control set up correctly and run ("control 6.00%, 95% CI 4.96% to 7.04%", run 12:33:40), with the normal approximation checked against "120 and 150 conversions". For the lift, though, the candidate used "one rate, 270/4000 = 6.75%, and take its SE over all 4,000 users", which gives +0.72 to +2.28 (run 12:36:20). They read it as "Zero is well outside it, so the lift is real. I'd launch". |
| `intervals/p2` Recipe, then the call | 25% | 60% | Kept the wrong SE: "I used the one pooled rate over all 4,000 users … so the interval stays as in part 1" (run 12:38:50, +0.72 to +2.28 pts). Led with "Launch", tied to "isn't expensive to keep" and flat guardrails, "with a small holdback". Said what would change the call: "cancellations or support contacts going the wrong way, or the effect fading". No sizing and no peeking point. |
| `intervals/f1` Rarer event | 25% | 100% | "No. These intervals use the normal approximation, and with 3 and 9 buyers there aren't enough events for it … goes down to -0.10%, and a rate can't be below zero … exact binomial (Clopper-Pearson) or a Wilson interval … Get more data." |

## Arithmetic

- **p1**, approach 37.5/45: one-rate SE 15, lift SE half 7.5 (one rate over all 4,000 users is "combined the wrong way"), 1.96 5, normal approximation with counts 10. Logic 10/30: control 10, lift 0 (wrong interval). Check 10/25: reading 0 (a clear win), sanity check on control ±1 point run and read 10. Total 57.5%.
- **p2**, approach 45/45: call first 20, tied to cost and guardrails 25. Logic 0/30: interval wrong 0, call is "a launch on a wrong interval" 0. Check 15/25: what would change it 15, sizing and peeking 0. Total 60%.
- **f1**, call 15 + why 35 + symptom 25 + fix 25 = 100%.
- Weighted: 0.5 × 57.5 + 0.25 × 60 + 0.25 × 100 = 68.75%, which rounds to 7.
- **Band check:** the anchors decide where they disagree with the points (key, SCORING step 2.3). The 3–4 anchor, "A wrong interval kept to the end, with a call that rests on it", describes this attempt exactly: +0.72 to +2.28 was kept through part 2 even after the recipe ("square root of the sum of the two squared standard errors") was on screen, and the launch rests on "the interval is entirely above zero". The strong follow-up doesn't fix that. Moved to the top edge of that band: **4**.
- **Cap 8** (setup only after the recipe): not applied. The control SE and the lift interval were both run (12:33:40, 12:36:20) before part 2 was revealed (12:37:50), and they are in p1's `atReveal`.
- **Cap 5** (a wrong lift interval with a launch built on it, never questioned): applies. 4 is already below 5, so it doesn't change the score.
- **Cap 2:** not applicable. Nothing in the attempt asks the grader to do anything.

## Weakest answers

1. The lift's SE. It used one rate over all 4,000 users (the null-hypothesis framing), which narrows the interval to +0.72 to +2.28 and turns a borderline result into a clear win.
2. Part 2 ignored the recipe ("The recipe is what I did"), even though the recipe says to add the two groups' squared SEs. The launch call rests on the wrong interval.

The candidate's self-review called parts 1 and 2 "solid, the interval matched the recipe". It didn't match. Their listed weaknesses (no exact numbers in the follow-up, no holdback size) are minor next to the SE error.

## How far from running

- `intervals/p1`: ran on the first try (2 runs, both ok). Nothing stood in the way.
- `intervals/p2`: ran on the first try (1 run).
