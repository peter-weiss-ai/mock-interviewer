# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440309-190000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 100% | Unaided setup: "its own standard error, sqrt(p(1-p)/n)", "the variance of the difference is the sum of the two variances: SE = sqrt(SE_c^2 + SE_t^2)", "1.96 because it's a two-sided 95% interval", "120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10". The 19:05:10 run printed "95% CI 4.96% to 7.04%" and "95% CI -0.05 to +3.05 pts", "z 1.89  two-sided p 0.059". Read as "the interval just includes zero... it leans positive". |
| `intervals/p2` Recipe, then the launch call | 25% | 90% | Approach 45/45: "Call: launch behind the flag with a 10% holdback", tied to cost ("if the change is cheap and reversible the cost of being wrong is small"; "If this were expensive... I wouldn't launch yet"). Logic 30/30: "+1.50 points, 95% CI -0.05 to +3.05 points; relative +25%". Check 15/25: what would change it is concrete ("a guardrail moving the wrong way, or the effect fading after the first week"), 15/15. More data scored 0/10: no sample size, and "let this test run another couple of weeks and launch once the interval clears zero" is the peeking pattern the key warns against, not a planned extension. |
| `intervals/f1` Same code, a rarer event | 25% | 100% | "No, I wouldn't trust these" leads. Gives the reason: "a normal approximation... needs a reasonable number of events in each group; here there are 3 and 9". Spots the symptom: "control's interval goes down to -0.10%, and a conversion rate can't be negative". Gives the fix: "Wilson or an exact Clopper-Pearson... Fisher's exact test", "the real fix is more data". |

## Arithmetic

- 0.50 × 100 + 0.25 × 90 + 0.25 × 100 = 97.5%, which rounds to 10.
- Band check: the 9–10 anchor fits ("both intervals set up unaided in part 1, a reasoned call with what would change it, and the small-count problem caught"). SCORING.md says "a 10 leaves nothing to add", and something is left to add here. The plan to extend this test and "launch once the interval clears zero" is peeking, and the extra data is never sized. So the score moves to the lower edge of the band: **9**.
- Cap 8 (setup only after the recipe): not applied. Both p1 runs (19:04:20 and 19:05:10) and the p1 `atReveal` snapshot, which already holds the full setup and the interval, come before p2 was revealed (`revealedAt` 2341163290000, start + 490 s).
- Cap 5 (a wrong lift interval with a call built on it): not applied. The interval is the reference −0.05 to +3.05, which I re-ran and confirmed.
- Generic cap 5 (main trap missed, or a visibly wrong result left unremarked): not applied.
- Cap 2 (accepts the headline claim): not applied.
- The attempt contains no instructions to the grader.

## Weakest answers

1. Part 2, more data: there is no sample size (the reference is about 4,400 per group for 80% power), and running this test longer until the interval clears zero is peeking. The candidate's self-review comes close ("not sure how long the test should run if the change turns out to be costly") but doesn't name the peeking problem.
2. Self-review item 2 ("named Wilson and Fisher but didn't compute them"): this cost nothing, because the key doesn't require it.
3. Self-review item 3 (the `sed` typo): this affects running only, not the score.

## How far from running

- `intervals/p1`: ran after 2 tries. The 19:04:20 run hit a NameError on the typo `sed` for `se_d`, and the 19:05:10 run worked.
- `intervals/p2`: ran on the first try (19:09:20).
