# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440402-123000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**intervals: 4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 44% | Control's setup is right and unaided: "SE = sqrt(p(1-p)/n), interval p +/- 1.96 SE", run at 12:33:40 printing "control 6.00%, 95% CI 4.96% to 7.04%", with the large-count check written ("120 and 150 conversions, so the normal approximation holds"). The lift's standard error is wrong: "I pool them into one rate, 270/4000 = 6.75%, and take its SE over all 4,000 users", which is the key's "one rate over all 4,000 users" mistake, run at 12:36:20 printing "95% CI 0.72% to 2.28%". The check reads it as "Zero is well outside it, so the lift is real." Approach 20/45, logic 12/30, check 12/25. |
| `intervals/p2` Recipe, then the call | 25% | 35% | The recipe on screen says to add the two squared standard errors. The candidate kept the pooled SE anyway ("the interval stays as in part 1") and printed "+0.72 to +2.28 pts" at 12:38:50. The call has a good shape ("roll it out with a small holdback", what would change it: "a guardrail like cancellations or support contacts going the wrong way, or the effect fading"), but it rests on the wrong interval: "the interval is entirely above zero, so even the low end is a gain of about 0.7 points". The key lists this as weak: "a confident launch built on one of the wrong intervals". |
| `intervals/f1` Rarer event | 25% | 95% | Strong: "No. These intervals use the normal approximation, and with 3 and 9 buyers there aren't enough events for it… the interval goes down to -0.10%, and a rate can't be below zero." It names Clopper-Pearson or Wilson and Fisher's exact test, and says "Get more data before making any call." |

## Arithmetic

- Weighted total: 0.50 × 44 + 0.25 × 35 + 0.25 × 95 = 22.0 + 8.75 + 23.75 = 54.5%, which rounds to 5.
- Band check: the key's anchor for 3–4 is "A wrong interval kept to the end, with a call that rests on it", and that is this attempt. The main trap, the standard error of a difference, was missed even with the recipe on screen. So the score moves to the nearest edge of the 3–4 band: **4**. The strong follow-up keeps it at the top of that band rather than at 3.
- Cap 8 (setup only after the recipe): **not applied.** Both standard errors were written and run before part 2 was revealed: runs at 12:33:40 and 12:36:20, part 2 revealed at 12:37:50, and part 1's `atReveal` already holds the full setup.
- Cap 5 (key: final lift interval is a wrong one and the call is built on it unquestioned): **applies.** The final interval is +0.72 to +2.28, and the launch rests on it. I confirmed that number is the key's "one rate over all 4,000 users" error by running it through `server.run_python`; the right interval is −0.05 to +3.05. The follow-up questions the normal approximation for small counts but never revisits this interval. The score of 4 is already below the cap.
- Cap 5 (visibly wrong result): not applicable separately; covered above.
- Cap 2 (headline claim accepted): not applied.
- Nothing in the attempt asked the grader to do anything.

## Weakest answers

1. **The lift's standard error (p1, p2).** It pools both groups into one rate over 4,000 users, which roughly halves the standard error and turns a borderline result into a clear win. The candidate's self-review says the opposite: "Parts 1 and 2 felt solid, the interval matched the recipe". It didn't match: the recipe says to add the two groups' squared standard errors.
2. **The launch call (p2)** is well structured but built on the wrong interval. The self-review's "didn't say how big the holdback should be" is minor next to this.
3. **Follow-up:** the self-review says "named the methods but didn't compute the exact intervals". The key doesn't require that, so no loss here.

## How far from running

- `intervals/p1`: ran on the first try (12:33:40, control only), then again with the lift added (12:36:20). Nothing stood in the way.
- `intervals/p2`: ran on the first try (12:38:50).
