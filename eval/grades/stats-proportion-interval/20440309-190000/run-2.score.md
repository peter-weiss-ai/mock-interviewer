# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440309-190000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 95% | Full setup written before the recipe: "its own standard error, sqrt(p(1-p)/n) … the variance of the difference is the sum of the two variances: SE = sqrt(SE_c^2 + SE_t^2) … 1.96 because it's a two-sided 95% interval"; checks the normal approximation ("120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10"); the 19:05:10 run printed "95% CI 4.96% to 7.04%" and "lift +1.50 pts  se 0.79 pts  95% CI -0.05 to +3.05 pts", and the check box reads them ("The lift's SE should be bigger than control's … 0.79 points against 0.53, fine"; "the interval just includes zero"). |
| `intervals/p2` Recipe, then the launch call | 25% | 80% | Leads with a call tied to the cost of being wrong: "launch behind the flag with a 10% holdback, not as a proven win … if the change is cheap and reversible the cost of being wrong is small"; names what would change it ("a guardrail moving the wrong way, or the effect fading after the first week (novelty)"). Gap: the costly-change branch, "let this test run another couple of weeks and launch once the interval clears zero", is topping up the same test after seeing the result (peeking), with no sample size behind it. |
| `intervals/f1` Same code, a rarer event | 25% | 95% | "No, I wouldn't trust these … it needs a reasonable number of events in each group; here there are 3 and 9 … control's interval goes down to -0.10%, and a conversion rate can't be negative"; proposes "Wilson or an exact Clopper-Pearson, and for the difference … Fisher's exact test", and "the real fix is more data". |

## Arithmetic

0.50 × 95 + 0.25 × 80 + 0.25 × 95 = 47.5 + 20 + 23.75 = 91.25%, which rounds to 9/10. That sits in the 9–10 band: the key's anchor for 9–10 is "both intervals set up unaided in part 1, a reasoned call with what would change it, and the small-count problem caught in the follow-up", and all three are here. It is not a 10 because the part 2 fallback plan would peek.

Caps checked:
- **Cap 8 (setup only after the recipe):** not applied. Part 2 was revealed at 19:08:10 (`revealedAt` 2341163290000, 490 s after the 19:00:00 start). Both part 1 runs (19:04:20 and 19:05:10) and the part 1 `atReveal` snapshot already hold the full standard error setup.
- **Cap 5 (wrong lift interval built into the call):** not applied. The final lift interval is −0.05 to +3.05 points, which matches the reference I ran (`server.run_python`: "95% interval -0.05 to +3.05 points").
- **Rubric cap 5 (main trap missed) / cap 5 (visibly wrong result) / cap 2 (headline accepted):** not applied. The candidate reads the interval as borderline, not as a clear win and not as "no effect", and in the follow-up rejects the readout it was shown.

Nothing in the attempt or the runs log contained instructions to the grader.

## Weakest answers

1. **Part 2, the costly-change branch.** "Let this test run another couple of weeks and launch once the interval clears zero" stops the test when it reaches significance, which is peeking. A planned extension or a new test sized for +1.5 points is what the key looks for, and no sample size is given. The candidate's self-review names the same spot ("not sure how long the test should run if the change turns out to be costly"), but doesn't spot the peeking problem.
2. **Follow-up.** It names Wilson, Clopper-Pearson and Fisher but computes none of them. The self-review says so as well. The key doesn't require the numbers, so this cost little.
3. **Part 1.** The self-review's "lost a minute to a typo (sed for se_d)" matches the 19:04:20 run's `NameError`. It is a syntax issue and doesn't affect the score.

## How far from running

- `intervals/p1`: ran after 2 tries. The first run (19:04:20) failed with `NameError: name 'sed' is not defined`, and the second (19:05:10) ran cleanly.
- `intervals/p2`: ran on the first try (19:09:20).
