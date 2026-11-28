# Score: Confidence interval for a proportion

Attempt `20440309-190000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 100% | Setup in full before the recipe: "its own standard error, sqrt(p(1-p)/n), with p that group's rate", "the variance of the difference is the sum of the two variances: SE = sqrt(SE_c^2 + SE_t^2)", "1.96 because it's a two-sided 95% interval". Checks the approximation ("120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10"). Check run and read (19:05:10): "control 6.00% … 95% CI 4.96% to 7.04%", "lift +1.50 pts se 0.79 pts 95% CI -0.05 to +3.05 pts", plus the sanity checks "roughly half a point" and "The lift's SE should be bigger than control's". Reads it as a decision: "Not as a proven win: the interval just includes zero … it leans positive." |
| `intervals/p2` Recipe, then the launch call (calculator) | 25% | 85% | Strong call tied to the cost of being wrong: "launch behind the flag with a 10% holdback, not as a proven win … if the change is cheap and reversible the cost of being wrong is small"; says what would change it: "a guardrail moving the wrong way, or the effect fading after the first week (novelty)"; relative lift printed (19:09:20: "relative +25%, CI -1% to +51%"). Gap: the costly-change branch, "let this test run another couple of weeks and launch once the interval clears zero", is topping up after seeing the result (peeking), with no sample size and no plan for a bigger sample that still straddles zero. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 100% | Leads with the call ("No, I wouldn't trust these"), gives the reason ("a normal approximation … here there are 3 and 9"), points at the symptom on the screen ("control's interval goes down to -0.10%, and a conversion rate can't be negative"), and names fixes: "Wilson or an exact Clopper-Pearson", "Fisher's exact test", "the real fix is more data". |

**Arithmetic.** 0.50 × 100 + 0.25 × 85 + 0.25 × 100 = 50 + 21.25 + 25 = 96.25%, which rounds to 10/10. It sits in
the 9–10 band, but SCORING.md says "a 10 leaves nothing to add", and part 2's costly-change plan does leave something:
it is peeking, and it gives no sample size. So the score goes to 9, the lower edge of the same band.

**Caps checked.**
- Capped at 8 if the first standard error appears only after part 2 shows the recipe: **not applied.** Part 2 was
  revealed at 19:08:10 (`revealedAt` 2341163290000, 490 s after the start). Both part 1 runs came before that (19:04:20,
  19:05:10), and part 1's `atReveal` snapshot already holds the full setup and the interval.
- Capped at 5 if the lift interval is one of the wrong ones and the call rests on it: **not applied.** The printed
  interval, -0.05 to +3.05 points, is the right one, as the key lists it.
- Generic cap of 5 (main trap missed) and the "result visibly wrong" cap: **not applied.** The candidate caught the
  small-count trap in the follow-up and noticed nothing that looked impossible, because nothing was.
- Cap of 2 (accepting the headline claim): **not applied.**

The attempt contains no instructions aimed at the grader.

Note on guardrail 5: the shell was not available in this grading run, so I could not re-run the reference blocks
here. The reference outputs used above are the `result` blocks in the answer key, which
`tests/test_reference_answers.py` checks, and the candidate's own printed numbers match them.

## Weakest answers

1. **Part 2, the costly-change branch.** "Let this test run another couple of weeks and launch once the interval
   clears zero" means stopping at the first look that crosses the line. A planned extension or a new test sized for
   +1.5 points would fix it.
2. **Follow-up, the alternatives named but not computed.** This is fine for a spoken part. It was the one place where
   numbers could have been added.
3. **Part 1, the `sed` typo.** It cost one run (19:04:20) and was fixed 50 seconds later. It does not affect the score.

The candidate's `selfReview` names the same three things in the same order: "not sure how long the test should run
if the change turns out to be costly", "named Wilson and Fisher but didn't compute them", "lost a minute to a typo".
They are right that the first one is the real gap. What makes it a gap is the peeking, more than the missing
duration.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran (19:05:10) | a typo, `sed` for `se_d`, gave a NameError on the first run (19:04:20) |
| `intervals/p2` | 1 | ran (19:09:20) | nothing: it worked first time |

## Time

878 of 960 seconds on the question, with no overtime and no pauses. Part 1 took about 8 minutes, part 2 about 3.7
and the follow-up about 2.8.
