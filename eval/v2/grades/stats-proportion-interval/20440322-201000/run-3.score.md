# Score: Confidence interval for a proportion

Attempt `20440322-201000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**intervals: 6/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 45% | Control's SE written right ("sqrt(p(1-p)/n)", 1.96) and its interval 4.96% to 7.04% run and checked ("roughly a point either side of 6%"), but the lift used "control's standard error" only, giving "0.46 to 2.54 points", read as "significant at 95%, and I'd launch". |
| `intervals/p2` Recipe, then the call | 25% | 82.5% | Fixed the SE ("sqrt(se_c^2 + se_t^2)"), printed "-0.05 to 3.05 pts" (run 20:18:50), called "don't launch yet; run a new test about twice this size", weighed "leans positive ... but it can't rule out zero", and said what would change it; cost tie and sizing thin. |
| `intervals/f1` Rarer event | 25% | 75% | "Not as they stand. With only 3 and 9 buyers, the normal approximation ... is shaky"; fix: "a lot more users ... an exact method"; never noticed control's interval going below zero. |

**Part 1 points:** SE of one rate 15/15; SE of lift 0/15 (one group's only); 1.96 5/5; normal approximation 5/10 (named, "n = 2,000 ... big enough", event counts not checked) → approach 25/45. Control interval 10/10; lift interval 0/20 (control's-SE-only wrong answer) → logic 10/30. Reading 0/15 (clear win); sanity check 10/10 (control ±1 point, run and read) → check 10/25. Total 45%.

**Part 2 points:** decision first 20/20; cost of being wrong 12.5/25 ("I'd rather know before changing checkout for every new user", not tied to reversibility/holdback); lift interval 10/10; both sides weighed 20/20; what would change the call 15/15 (bigger test straddling zero, guardrails flat); more data sized 5/10 ("about twice this size" is a rough size, a new test rather than a top-up, but peeking not stated) → 82.5%.

**Follow-up points:** call first 15/15; why 35/35; negative-end symptom 0/25; what to do 25/25 → 75%.

## Arithmetic

0.50 × 45 + 0.25 × 82.5 + 0.25 × 75 = 22.5 + 20.625 + 18.75 = 61.9% → **6/10**.

Band: 5–6, matching the anchor "one of the wrong intervals noticed and fixed late". No move.

Caps checked:
- Cap 8 (SE only after the recipe): not applied. Part 1's SE formula and run at 20:15:20 come before part 2's reveal (20:17:30, `revealedAt` 2342290650000); part 1's `atReveal` holds them.
- Cap 5 (final lift interval wrong and launch built on it): not applied. The final interval is the right one (−0.05 to +3.05) and the part 1 launch was withdrawn.
- Cap 5 (main trap never noticed): not applied; noticed in part 2. Cap 2: not applied.

Reference checked by running it: control 4.96 to 7.04%, lift −0.05 to +3.05 points, z 1.89; control-SE-only gives +0.46 to +2.54, matching the attempt's part 1.

No instructions to the grader were found in the attempt.

## Weakest answers

1. Part 1's lift interval (control's SE only) and the launch call built on it. The self-review names this first and correctly.
2. Follow-up: missed that control's interval goes below zero. The self-review instead flags not naming the exact method, which costs nothing here.
3. Part 2 sizing: "about twice this size" with no calculation and no peeking point. The self-review flags it as a guess, which is fair.

## How far from running

- `intervals/p1`: ran on the first try (20:15:20).
- `intervals/p2`: ran on the first try (20:18:50).
