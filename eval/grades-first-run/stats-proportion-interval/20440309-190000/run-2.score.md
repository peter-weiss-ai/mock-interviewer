# Score: Confidence interval for a proportion

Attempt `20440309-190000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 100% | Setup in full, before part 2 appeared: "its own standard error, sqrt(p(1-p)/n), with p that group's rate", "the variance of the difference is the sum of the two variances: SE = sqrt(SE_c^2 + SE_t^2)", "1.96 because it's a two-sided 95% interval". Checked the normal approximation ("120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10"). Check run and read: the 19:05:10 run printed "95% CI 4.96% to 7.04%" and "95% CI -0.05 to +3.05 pts", with a hand estimate ("roughly half a point, so about +/- 1 point around 6%") and "0.79 points against 0.53, fine". Read correctly: "Not as a proven win: the interval just includes zero ... it leans positive." |
| `intervals/p2` Recipe, then the launch call (calculator) | 25% | 75% | A strong call: "launch behind the flag with a 10% holdback, not as a proven win", tied to cost of being wrong ("if the change is cheap and reversible the cost of being wrong is small"), with what would change it ("a guardrail moving the wrong way, or the effect fading after the first week"), and the relative lift printed (19:09:20: "relative +25%, CI -1% to +51%"). The gap: for the costly case it says "let this test run another couple of weeks and launch once the interval clears zero", which is topping up a test that already ran its planned length until it crosses the line (peeking), and no sample size is given for a properly sized test. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 100% | Leads with the call ("No, I wouldn't trust these"), names the cause ("a normal approximation ... here there are 3 and 9"), points at the symptom on screen ("control's interval goes down to -0.10%, and a conversion rate can't be negative"), says the true interval is "lopsided, longer on the high side", and what to do: "Wilson or an exact Clopper-Pearson ... Fisher's exact test", plus "the real fix is more data". |

**Arithmetic.** 0.50 × 100 + 0.25 × 75 + 0.25 × 100 = 50 + 18.75 + 25 = 93.75%, which rounds to 9/10. That sits in the
9–10 band (both intervals unaided, a reasoned call with what would change it, the small-count problem caught), which
matches the key's anchor. Not 10: the peeking plan in part 2 is something left to add.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe:* not applied. Part 1's runs at
  19:04:20 and 19:05:10 and its `atReveal` snapshot (part 2 revealed at 19:08:10) already hold both standard errors
  and both intervals.
- *Capped at 5 if the final lift interval is one of the wrong ones and the call rests on it:* not applied. The final
  interval, −0.05 to +3.05 points, is the key's right one.
- *SCORING.md caps (main trap missed, visibly wrong result unnoticed, headline accepted):* not applied. The trap
  (an interval that just includes zero read as a decision) was handled, and nothing printed was implausible.

Nothing in the attempt or the runs log addressed the grader. The reference answers could not be re-run in this
grading session (shell access was denied), so the key's pasted outputs were used; the candidate's printed numbers
match them exactly.

## Weakest answers

1. **Part 2, the costly-change branch.** "Run another couple of weeks and launch once the interval clears zero" is
   peeking on a test that already ran its planned length; the extra users should come from a planned extension or a
   new test sized for a +1.5 point effect.
2. **Follow-up, methods named but not computed.** Fine for a spoken part; the key does not require the numbers.
3. **Part 1, the `sed` typo.** Cost one run (19:04:20) and about 50 seconds; it does not affect the score.

The candidate's own note names the same three ("not sure how long the test should run if the change turns out to be
costly", "named Wilson and Fisher but didn't compute them", "lost a minute to a typo"), in the same order of weight.
The first is the one that matters: the issue is less how long than the stopping rule.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran, both intervals printed | a `NameError` on `sed` for `se_d` in the first run (19:04:20), fixed by 19:05:10 |
| `intervals/p2` | 1 | ran, lift and relative lift printed | nothing: ran first time |

## Time

14:40 of 16:00, no pauses. Part 1 took about 8 minutes, part 2 about 3.7, and the follow-up about 2.8.
