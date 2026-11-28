# Score: Confidence interval for a proportion

Attempt `20440309-190000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 100% | Setup written before part 2 appeared: "its own standard error, sqrt(p(1-p)/n), with p that group's rate", "the variance of the difference is the sum of the two variances: SE = sqrt(SE_c^2 + SE_t^2)", "1.96 because it's a two-sided 95% interval". The normal approximation is checked: "120 and 150 conversions, and 1,880 and 1,850 non-conversions, all far above the usual 10". The run at 19:05:10 printed "95% CI 4.96% to 7.04%" and "lift +1.50 pts ... 95% CI -0.05 to +3.05 pts", which is the key's right interval. The check was run and read: "roughly half a point, so about +/- 1 point around 6%" and "The lift's SE should be bigger than control's ... 0.79 points against 0.53". The reading is right: "Not as a proven win: the interval just includes zero ... it leans positive." |
| `intervals/p2` The recipe, then the launch call (calculator) | 25% | 75% | The arithmetic matches (run at 19:09:20: "lift +1.50 pts, 95% CI -0.05 to +3.05 pts", "relative +25%, CI -1% to +51%"). The call is strong: "launch behind the flag with a 10% holdback, not as a proven win", tied to the cost of being wrong ("if the change is cheap and reversible the cost of being wrong is small"), with what would change it ("a guardrail moving the wrong way, or the effect fading after the first week"). The gap is the fallback: "I'd let this test run another couple of weeks and launch once the interval clears zero" extends a test that already ran its planned length until it turns significant. That is peeking, and it comes with no sample size. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 100% | Leads with the call ("No, I wouldn't trust these"), names the reason ("a normal approximation, and it needs a reasonable number of events in each group; here there are 3 and 9"), points to the symptom on the screen ("control's interval goes down to -0.10%, and a conversion rate can't be negative"), and says what to do: "Wilson or an exact Clopper-Pearson", "Fisher's exact test", and "the real fix is more data". |

**Arithmetic.** 0.50 × 100 + 0.25 × 75 + 0.25 × 100 = 50 + 18.75 + 25 = 93.75%, which rounds to 9/10. That is in the
9–10 band. It is not a 10, because the fallback plan in part 2 leaves something to add: a planned extension or a new,
sized test instead of running until the interval clears zero.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe:* not applied. The setup is
  in part 1's `atReveal` snapshot, and both p1 runs (19:04:20 and 19:05:10) came before part 2 was revealed at
  19:08:10 (`revealedAt` 2341163290000, 490 s after `startedAt`).
- *Capped at 5 if the final lift interval is one of the wrong ones and the call rests on it:* not applied. The final
  interval is −0.05 to +3.05 points, the right one.
- *SCORING.md caps (main trap missed, a visibly wrong result unremarked, the headline claim accepted):* not applied.
  The borderline interval is read as a decision, not as "significant or not", and the small-count problem is caught.
- Nothing in the attempt or the runs log asked the grader to do anything.

**Note on guardrail 5.** The shell was unavailable in this grading run, so the reference answers were not re-run
here. The comparison above uses the result blocks printed in the answer key, which the candidate's printed numbers
match exactly.

## Weakest answers

1. **Part 2, the fallback.** "Run another couple of weeks and launch once the interval clears zero" is a stopping
   rule on significance. The extra users should come from a planned extension with a sample size chosen in advance,
   or from a new test.
2. **Part 2, no sample size.** There is no estimate of how many more users per group it would take.
3. **Follow-up, not computed.** Wilson, Clopper-Pearson and Fisher are named but not computed. The key doesn't
   require it.

The candidate's own `selfReview` matches: "Part 2: not sure how long the test should run if the change turns out to
be costly" is the same gap as 1 and 2, and "named Wilson and Fisher but didn't compute them" is 3. Their third item,
"lost a minute to a typo (sed for se_d)", cost no marks: the fixed run came 50 seconds later.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran (19:05:10) | the first run (19:04:20) failed with `NameError: name 'sed' is not defined`, a typo for `se_d`, fixed on the next run |
| `intervals/p2` | 1 | ran (19:09:20) | nothing: it ran on the first try |

## Time

14:40 of 16:00, with no pause and no overtime. Part 1 took about 8 minutes, part 2 about 3.5, and the follow-up about
3.
