# Score: Confidence interval for a proportion

Attempt `20440322-201000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 6/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 45% | Approach 20 of 45: control's SE is right and unaided ("The standard error of a proportion is sqrt(p(1-p)/n)"), with the normal approximation assumed ("n = 2,000 per group is big enough"), but the lift's SE is the key's "control's standard error only" mistake, with a wrong reason: "I'll use control's standard error, since control is the baseline". Logic 15 of 30: control 4.96% to 7.04% is right; the lift "0.46 to 2.54 points" is wrong. Check 10 of 25: control's interval checked against "roughly a point either side of 6%", run and read (20:15:20); the lift interval was not questioned and led to "the lift is significant at 95%, and I'd launch". |
| `intervals/p2` Recipe, then the launch call (calculator) | 25% | 85% | Ran the corrected arithmetic (20:18:50: "se 0.793", "95% CI -0.05 to 3.05 pts") and named the part 1 error ("leaves out treatment's noise, so my interval was too narrow"). Call leads with a decision: "don't launch yet; run a new test about twice this size", reads the interval as leaning positive ("best guess +1.5 points, but it can't rule out zero"), ties it loosely to cost ("before changing checkout for every new user"), and says what would change it ("if the bigger test still straddles zero, I'd drop the change; if it clears zero with the guardrails flat, launch"). A new test, not a top-up, is the right instinct. Missing: no cheap-to-reverse / holdback branch, and the size is "a guess" by the candidate's own note. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 75% | Leads with the call ("Not as they stand"), gives the reason ("With only 3 and 9 buyers, the normal approximation ... is shaky") and the fix ("get a lot more users ... use an exact method for counts this small"). Misses the symptom on the screen, control's interval going below zero (−0.10%), and spends a sentence on "The lift interval includes zero", the reading the key calls weak on its own. |

**Arithmetic.** 0.50 × 45 + 0.25 × 85 + 0.25 × 75 = 22.5 + 21.25 + 18.75 = 62.5%, which rounds to 6/10. That is in
the 5–6 band and matches the key's anchor "one of the wrong intervals noticed and fixed late": the wrong lift interval
and a launch call on it in part 1, fixed only once part 2 showed the recipe.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe:* not applied. Control's SE
  was written and run at 20:15:20, before part 2 was revealed (20:17:30, part 1's `atReveal`). The difference's SE
  did come only after the recipe; that is already reflected in part 1's share, and the score is below 8 anyway.
- *Capped at 5 if the final lift interval is one of the wrong ones and the launch call rests on it:* not applied.
  The final interval (−0.05 to +3.05) is right, and the call was rebuilt on it.
- *Rubric cap 5 (main trap never noticed) and cap 2 (headline accepted):* not applied; the candidate noticed and
  corrected the trap in part 2.
- Nothing in the attempt asks the grader to do anything.

## Weakest answers

1. **Part 1, the lift's standard error.** Control's SE alone, justified as "the baseline", gives +0.46 to +2.54,
   which excludes zero and led to a confident launch. Only the recipe brought out the sum of squares.
2. **Follow-up, the symptom.** The negative lower end for control's rate is on the screen and never mentioned; the
   lift-includes-zero sentence reads the output rather than questioning it.
3. **Part 2, the sample size.** "About twice this size" is unquantified.

The candidate's `selfReview` names the same three in the same order of weight ("used only control's SE for the
lift ... called a launch on it", "should have said which exact method", "'about twice the size' was a guess"). The
self-review misses the follow-up's real gap: not naming the method matters less than not spotting the below-zero
interval. On size, "twice" is in the right range for a properly powered test, so it was a better guess than it felt.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran (20:15:20) | nothing; ran first time |
| `intervals/p2` | 1 | ran (20:18:50) | nothing; ran first time |

## Time

14:18 on the question (858 s) of 16:00, with a 4:30 pause. Part 1 took about 7.5 minutes, part 2 about 3.5 after
the pause, and the follow-up about 3.
