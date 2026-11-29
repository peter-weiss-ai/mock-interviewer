# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440309-190000`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

intervals: **9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 100% | Approach: "its own standard error, sqrt(p(1-p)/n)", "SE = sqrt(SE_c^2 + SE_t^2)", "1.96 because it's a two-sided 95% interval", and "120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10" (45/45). The run at 19:05:10 prints control "4.96% to 7.04%" and lift "+1.50 pts ... 95% CI -0.05 to +3.05 pts", both matching the reference (30/30). Check: "the interval just includes zero ... it leans positive", plus "roughly half a point, so about +/- 1 point around 6%" and "z 1.89, p 0.059", run and read (25/25). |
| `intervals/p2` Recipe, then the launch call | 25% | 90% | Call: "launch behind the flag with a 10% holdback, not as a proven win", tied to cost: "if the change is cheap and reversible the cost of being wrong is small ... If this were expensive to build or hard to undo, I wouldn't launch yet" (45/45). Interval right, and both sides weighed: "leans positive and only just touches zero", relative "+25%, CI -1% to +51%" (30/30). What would change the call: "a guardrail moving the wrong way, or the effect fading after the first week (novelty)" (15/15). More data: "let this test run another couple of weeks and launch once the interval clears zero" gives no size and is itself the peeking the key warns about (0/10). |
| `intervals/f1` Same code, a rarer event | 25% | 100% | Leads with "No, I wouldn't trust these" (15/15); "a normal approximation ... needs a reasonable number of events in each group; here there are 3 and 9" (35/35); "control's interval goes down to -0.10%, and a conversion rate can't be negative" (25/25); "Wilson or an exact Clopper-Pearson ... Fisher's exact test", and "the real fix is more data" (25/25). |

## Arithmetic

0.50 × 100 + 0.25 × 90 + 0.25 × 100 = 97.5%, so 9.75, which rounds to 10. The band check moves it to 9. SCORING.md says "A 10 leaves nothing to add", and part 2 does leave something to add: its fallback plan, to extend the test after seeing the result and "launch once the interval clears zero", is peeking, and it gives no sample size (about 4,400 per group for 80% power in the reference). Everything else matches the key's 9–10 anchor: both intervals unaided, a reasoned call with what would change it, and the small-count problem caught.

Caps checked:
- **Cap 8, setup only after the recipe: not applied.** Part 2 was revealed at 2341163290000 ms (19:08:10). Part 1's `atReveal` snapshot already holds the full setup, and both part-1 runs (19:04:20, 19:05:10) came before the reveal.
- **Cap 5, a wrong interval behind the launch call: not applied.** The final interval is −0.05 to +3.05, which is right. The reference was rerun through `server.run_python` and agrees.
- **SCORING.md cap 5, an output that is visibly wrong and goes unnoticed: not applied.** None of the outputs were wrong.
- **SCORING.md cap 2, accepting the headline claim: not applied.** The candidate questioned the follow-up readout.
- Nothing in the attempt addressed the grader.

## Weakest answers

1. Part 2, more data: no sample size, and a plan to run "another couple of weeks and launch once the interval clears zero", which is peeking.
2. Follow-up: Wilson, exact and Fisher are named but not computed. The key doesn't require this.

The candidate's `selfReview` matches both: "not sure how long the test should run if the change turns out to be costly" and "named Wilson and Fisher but didn't compute them". The third item ("lost a minute to a typo (sed for se_d)") is syntax only and doesn't affect the score.

## How far from running (not part of the score)

- `intervals/p1`: ran after 2 tries. The first run (19:04:20) failed with `NameError: name 'sed' is not defined`, a typo for `se_d`, and was fixed at 19:05:10.
- `intervals/p2`: ran on the first try (19:09:20).
