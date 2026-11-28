# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440402-123000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 42% | Control's setup is right and unaided ("SE = sqrt(p(1-p)/n), interval p +/- 1.96 SE", with "Large counts, 120 and 150 conversions, so the normal approximation holds"), and the 12:33:40 run printed "4.96% to 7.04%". The lift's standard error is the key's listed wrong answer "one rate over all 4,000 users": "I pool them into one rate, 270/4000 = 6.75%, and take its SE over all 4,000 users", giving "+0.72 to +2.28 points", read as "Zero is well outside it, so the lift is real. I'd launch". Approach ~20/45, logic ~12/30, check ~10/25 (the control check was run and read; the lift check was read wrongly). |
| `intervals/p2` Recipe, then the launch call | 25% | 35% | The recipe said the SE of the difference is the square root of the sum of the two squared SEs. The candidate wrote "The recipe is what I did" and kept "the one pooled rate over all 4,000 users", printing "+0.72 to +2.28 pts" at 12:38:50. The call has a good structure ("roll it out with a small holdback"; would change their mind on "a guardrail like cancellations or support contacts going the wrong way, or the effect fading"), but it rests on "the interval is entirely above zero", which is false for the right interval. |
| `intervals/f1` Same code, a rarer event | 25% | 95% | Strong: "No… with 3 and 9 buyers there aren't enough events for it. You can see it in control's row: the interval goes down to -0.10%, and a rate can't be below zero." Names Clopper-Pearson / Wilson and Fisher's exact test, and "Get more data before making any call." It doesn't go back and question the part 1 SE. |

## Arithmetic

0.50 × 42 + 0.25 × 35 + 0.25 × 95 = 21.0 + 8.75 + 23.75 = 53.5%, which rounds to 5.

- **Band check:** the answer key's anchor for 3–4 is "A wrong interval kept to the end, with a call that rests on it." That describes this attempt exactly. The wrong lift interval was written before the recipe, kept after the recipe contradicted it, and the launch call stands on it. So the score moves from 5 to 4, the nearest edge of that band. The strong follow-up keeps it at the top of the band, not at 3.
- **Cap 8 (setup only after the recipe):** not applied. The first standard error (control's) was in the run at 12:33:40, and part 2 was revealed at 12:37:50 (`revealedAt` 2343213470000). Part 1's `atReveal` already holds both SEs.
- **Cap 5 (key: final lift interval is a listed wrong one, and the launch call rests on it unquestioned):** applies. The final interval is "+0.72 to +2.28" (one rate over all 4,000 users), and the launch call rests on "Zero is well outside it". This doesn't lower the score further, since 4 is already below 5.
- **Cap 5 (visibly wrong result unnoticed):** not applied separately. It is the same issue as above.
- **Cap 2 (headline claim accepted):** not applicable.
- **Guardrail 9:** the attempt contains no instructions aimed at the grader.

The reference answers were run through `server.run_python`: control 4.96% to 7.04%; lift −0.05 to +3.05 points; the one-rate-over-4,000 version gives +0.72 to +2.28. That matches the candidate's printed number for the wrong method.

## Weakest answers

1. **The lift's standard error (p1, carried into p2).** The candidate pooled both groups into one rate and divided by 4,000. That treats the difference like a single proportion over 4,000 users, which understates the SE by about half and turns a borderline result into a "clear" win.
2. **Not checking against the recipe (p2).** The recipe said to add the two squared SEs, and the candidate said it "is what I did" when it wasn't.
3. **The launch call rests on that number.** The structure (holdback, guardrails, fading effect) is good, but the premise "even the low end is a gain of about 0.7 points" is wrong.

The candidate's `selfReview` ranks things almost the other way round. It calls parts 1 and 2 "solid, the interval matched the recipe" and points to the follow-up ("didn't compute the exact intervals") and the holdback size as the weak spots. The follow-up was actually the strongest part, and it needed no computation. The real gap is the one the self-review marks as solid.

## How far from running

- `intervals/p1`: ran on the first try (2 runs, 12:33:40 and 12:36:20, both ok). Nothing stood in the way; the error is statistical, not syntactic.
- `intervals/p2`: ran on the first try (1 run, 12:38:50, ok).
