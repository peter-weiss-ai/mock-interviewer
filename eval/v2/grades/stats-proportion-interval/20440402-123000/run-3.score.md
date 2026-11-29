# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440402-123000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 57.5% | Control right and unaided ("SE = sqrt(p(1-p)/n), interval p +/- 1.96 SE", run at 12:33:40 printed "4.96% to 7.04%"), but the lift uses "one pooled rate, 270/4000 = 6.75%, and take its SE over all 4,000 users", giving "+0.72 to +2.28 points", read as "Zero is well outside it, so the lift is real." |
| `intervals/p2` Recipe, then the launch call | 25% | 47.5% | Kept the wrong interval ("so the interval stays as in part 1"; run at 12:38:50 printed "+0.72 to +2.28 pts") and launched on it: "the interval is entirely above zero"; good holdback and what-would-change-my-mind ("cancellations or support contacts going the wrong way, or the effect fading"). |
| `intervals/f1` Same code, a rarer event | 25% | 100% | "No. These intervals use the normal approximation, and with 3 and 9 buyers there aren't enough events for it… goes down to -0.10%, and a rate can't be below zero… Wilson… Get more data before making any call." |

**Part 1 points:** SE of one rate 15/15; SE of the lift 7.5/15 (half: "one rate over all 4,000 users", which the key lists as combining the groups the wrong way, not the acceptable pooled test SE); 1.96 5/5; normal approximation with counts ("120 and 150 conversions") 10/10; control interval 10/10; lift interval 0/20 (a wrong interval from the key's list); reading 0/15 ("the lift is real", a clear win); sanity check 10/10 (control ±1 point was predicted and confirmed by the run). Total 57.5.

**Part 2 points:** decision first 20/20 ("Launch… with a small holdback"); cost of being wrong 12.5/25 (assumes "isn't expensive to keep" and flat guardrails, but doesn't say how a costly change would move the call); lift interval 0/10; call rests on the interval 0/20 (a launch on a wrong interval); what would change the call 15/15; more data sized and planned 0/10. Total 47.5.

## Arithmetic

0.50 × 57.5 + 0.25 × 47.5 + 0.25 × 100 = 28.75 + 11.875 + 25 = 65.6%, which rounds to 7.

- **Band check:** the key's anchor for 3–4 is "A wrong interval kept to the end, with a call that rests on it". That is this attempt, since the wrong interval appears in part 1, is re-printed in part 2 and drives the launch. The anchors decide the band, so the score moves to the nearest edge of 3–4: **4**.
- **Cap 8 (setup only after the recipe):** not applied. The first standard error ran at 12:33:40, and part 2 was revealed at 12:37:50 (`revealedAt` 2343213470000). Part 1's `atReveal` already holds both setups.
- **Cap 5 (wrong lift interval, launch built on it without questioning):** applies. The final interval is +0.72 to +2.28 (the reference is −0.05 to +3.05), and the launch rests on "entirely above zero". The recipe's "square root of the sum of the two squared standard errors" was in view and was not followed. The follow-up questions the small-count intervals, not this one. This cap doesn't lower 4.
- **Cap 5 (visibly wrong result):** not applicable. **Cap 2:** not applicable.
- Nothing in the attempt asked the grader to do anything.

Final: **4/10**.

## Weakest answers

1. **The lift's standard error (p1 and p2).** The candidate used one rate over all 4,000 users, which roughly halves the standard error and turns a borderline result into a clear win. In part 2 the recipe said to add the two squared standard errors, but the candidate answered "The recipe is what I did."
2. **The launch call (p2).** It rests on the wrong interval, and it doesn't size more data or mention peeking.

The self-review lists the follow-up's missing computed intervals and the holdback size as the weak spots, and calls parts 1 and 2 "solid, the interval matched the recipe". It misses the main error: the interval did not match the recipe. The follow-up was the strongest part, and the key doesn't require the intervals to be computed.

## How far from running

- `intervals/p1`: ran on the first try (2 runs, both clean).
- `intervals/p2`: ran on the first try (1 run).
