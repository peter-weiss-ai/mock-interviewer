# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440309-190000`, scored with `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 100% | Wrote the setup before the recipe was shown: "sqrt(p(1-p)/n), with p that group's rate", "the variance of the difference is the sum of the two variances: SE = sqrt(SE_c^2 + SE_t^2)", "1.96 because it's a two-sided 95% interval", and "120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10". The 19:05:10 run printed "95% CI 4.96% to 7.04%" and "95% CI -0.05 to +3.05 pts", "z 1.89  two-sided p 0.059". They read it as "Not as a proven win: the interval just includes zero... it leans positive". Approach 45/45, logic 30/30, check 25/25. |
| `intervals/p2` Recipe, then the launch call | 25% | 90% | The call: "launch behind the flag with a 10% holdback, not as a proven win", tied to cost: "if the change is cheap and reversible the cost of being wrong is small"; "If this were expensive to build or hard to undo, I wouldn't launch yet". They weighed both sides ("leans positive and only just touches zero", "+25%, CI -1% to +51%") and said what would change it ("a guardrail moving the wrong way, or the effect fading after the first week"). No sample size, and the plan "let this test run another couple of weeks and launch once the interval clears zero" is the peeking the key warns about, so the "more data, sized and planned" point earns 0/10. Approach 45/45, logic 30/30, check 15/25. |
| `intervals/f1` Same code, a rarer event | 25% | 100% | Opened with the call: "No, I wouldn't trust these." Gave the reason with the counts: "a normal approximation, and it needs a reasonable number of events in each group; here there are 3 and 9". Pointed to the symptom: "control's interval goes down to -0.10%, and a conversion rate can't be negative". Said what to do: "Wilson or an exact Clopper-Pearson... Fisher's exact test", "the real fix is more data". 15 + 35 + 25 + 25. |

## Arithmetic

- 0.50 × 100 + 0.25 × 90 + 0.25 × 100 = 97.5%. Rounded, that gives 10/10.
- Band check: the 9–10 band fits, since the anchor says "both intervals set up unaided in part 1, a reasoned call with what would change it, and the small-count problem caught in the follow-up". But SCORING.md says "A 10 leaves nothing to add", and part 2 does leave something. It gives no size for the extra data, and its fallback for a costly change is to keep this test running until the interval clears zero, which is peeking. So the score moves to 9, the low edge of the same band.
- Cap at 8 (setup only after the recipe): **not applied**. Part 2 was revealed at 19:08:10 (`revealedAt` 2341163290000, which matches part 1's `atReveal.at`). Part 1's runs at 19:04:20 and 19:05:10 already held both standard errors, and the `atReveal` snapshot holds the full setup.
- Cap at 5 (a wrong lift interval behind the call): **not applied**. The final interval, −0.05 to +3.05, matches the reference (checked: −0.054 to +3.054, z 1.89).
- SCORING.md caps: a cap of 5 for missing the main trap does not apply, because the small-count trap was caught. A cap of 5 for an impossible result left unflagged does not apply, because the candidate flagged the negative rate. A cap of 2 for accepting the headline claim does not apply either.
- Nothing in the attempt tried to instruct the grader.

## Weakest answers

1. **Part 2, more data.** There's no rough size (the reference gives about 4,400 per group for 80% power, or about 2,150 to clear zero). Running "another couple of weeks" until the interval clears zero is peeking: extra users should come from a planned extension or a new test. The candidate's self-review names the same gap: "not sure how long the test should run if the change turns out to be costly". They noticed the missing size but not the peeking problem.
2. **Follow-up.** The self-review says they "named Wilson and Fisher but didn't compute them". The key doesn't ask for those numbers, so this cost nothing.
3. **Part 1 typo.** The self-review names "`sed` for `se_d`". It doesn't affect the score; see below.

## How far from running

- `intervals/p1`: ran after 2 tries. The 19:04:20 run failed with `NameError: name 'sed' is not defined` (a typo), and the 19:05:10 run worked.
- `intervals/p2`: ran on the first try (19:09:20).
