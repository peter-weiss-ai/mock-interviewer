# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440309-190000`, answer key `grader_notes/stats-proportion-interval.md`, rubric `rubric/SCORING.md`.

**9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 97% | Setup written before the recipe: "its own standard error, sqrt(p(1-p)/n) ... SE = sqrt(SE_c^2 + SE_t^2) ... 1.96 because it's a two-sided 95% interval on the normal approximation"; checked the approximation ("120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10"); sanity check run and read ("The lift's SE should be bigger than control's ... 0.79 points against 0.53, fine"); the run at 19:05:10 printed "95% CI -0.05 to +3.05 pts". |
| `intervals/p2` Recipe, then the launch call | 25% | 85% | Strong call tied to the cost of being wrong: "launch behind the flag with a 10% holdback, not as a proven win ... What would change my mind: a guardrail moving the wrong way, or the effect fading after the first week". Gap: the fallback for a costly change is "let this test run another couple of weeks and launch once the interval clears zero", which is topping up after seeing the result (peeking) with no sample size; the key wants a planned extension or a new sized test. |
| `intervals/f1` Same code, a rarer event | 25% | 100% | "No, I wouldn't trust these ... here there are 3 and 9 ... control's interval goes down to -0.10%, and a conversion rate can't be negative"; names Wilson / Clopper-Pearson and Fisher's exact test, and "12 buyers in total can't support a decision either way, so the real fix is more data". |

## Arithmetic

0.50 × 97 + 0.25 × 85 + 0.25 × 100 = 48.5 + 21.25 + 25 = 94.75% → 9.475 → **9**. That fits the 9–10 anchor (both intervals unaided, a reasoned call with what would change it, small-count problem caught). Not 10: the part 2 extension plan has a peeking flaw.

Caps checked:
- **Cap 8 (setup only after the recipe):** not applied. Part 2 was revealed at 2341163290000 (19:08:10); the part 1 setup is in the `atReveal` snapshot and the correct run is at 19:05:10.
- **Cap 5 (wrong lift interval with a call built on it):** not applied. The final interval, −0.05 to +3.05 points, matches the reference.
- **Rubric cap 5 (visibly wrong result unremarked) / cap 2 (headline accepted):** not applied.

Nothing in the attempt asked the grader to do anything.

## Weakest answers

- Part 2: "run another couple of weeks and launch once the interval clears zero" is peeking; no estimate of the users needed. The candidate's self-review points at the same place ("not sure how long the test should run if the change turns out to be costly").
- Follow-up: the self-review notes "named Wilson and Fisher but didn't compute them". The key doesn't require that, so no marks were lost.
- Part 1: the self-review mentions the typo `sed`. Syntax only, so it doesn't count toward the score.

## How far from running

- `intervals/p1`: ran after 2 tries. The 19:04:20 run hit a NameError (`sed` for `se_d`), fixed at 19:05:10.
- `intervals/p2`: ran on the first try (19:09:20).
