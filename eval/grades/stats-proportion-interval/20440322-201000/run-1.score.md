# Score: Confidence interval for a proportion

Attempt `20440322-201000` · answer key [`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 6/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 42% | Approach 20 of 45: the single-rate SE is right ("sqrt(p(1-p)/n)", 1.96, "n = 2,000 per group is big enough for the normal approximation"), but the lift SE is wrong and argued for: "I'll use control's standard error, since control is the baseline". Logic 15 of 30: control "4.96% to 7.04%" is right; the lift "0.46 to 2.54 points" is the key's "control's standard error only" wrong answer (run 20:15:20). Check 7 of 25: control's interval sanity-checked ("roughly a point either side of 6%"); nothing questions the lift interval, and the box is used for the call instead: "The whole interval is above zero, so the lift is significant at 95%, and I'd launch". |
| `intervals/p2` Recipe, then the call | 25% | 85% | Names its own error: "In part 1 I used only control's SE, which leaves out treatment's noise, so my interval was too narrow." Prints "lift: 1.5 pts se 0.793 / 95% CI -0.05 to 3.05 pts" (run 20:18:50). The call commits and reasons: "don't launch yet; run a new test about twice this size ... leans positive, best guess +1.5 points, but it can't rule out zero". A new test, not a top-up of this one, avoids peeking. Says what would change the call ("if the bigger test still straddles zero, I'd drop the change; if it clears zero with the guardrails flat, launch"). Lost points: "about twice" is unworked (the candidate's own note says it was a guess), and the cost of being wrong is only touched on ("before changing checkout for every new user"); no launch-with-holdback option weighed. |
| `intervals/f1` A rarer event | 25% | 75% | Does not trust them, with the right reason: "With only 3 and 9 buyers, the normal approximation behind the plus-or-minus 1.96 formula is shaky". Says what to do: "get a lot more users ... and use an exact method for counts this small". Misses the symptom on the screen, control's interval going below zero (−0.10%), and the "lift interval includes zero" sentence reads the untrustworthy output at face value. |

**Arithmetic.** 0.50 × 42 + 0.25 × 85 + 0.25 × 75 = 21 + 21.25 + 18.75 = 61.0%, which rounds to 6/10. The 5–6 band
fits: the key's anchor for 5–6 is "one of the wrong intervals noticed and fixed late", which is exactly this attempt.
The lift's SE was fixed only once the recipe was on screen, so the 7–8 anchor ("needed the recipe, then finished the
arithmetic and made a reasoned call") is close, but part 1 also launched confidently on the wrong interval, which
keeps it at 6.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe*: not applied. Control's SE
  is in part 1's code, run at 20:15:20, before part 2 was revealed at 20:17:30, and it is in part 1's `atReveal`
  snapshot. (The difference SE did appear only after the recipe; that is scored in part 1, not as a cap.)
- *Capped at 5 if the final lift interval is one of the wrong ones and the call is built on it unquestioned*: not
  applied. The final interval, −0.05 to 3.05 points, is right, and the part 1 launch call was withdrawn.
- SCORING.md cap 5 (main trap missed and never noticed): not applied, noticed in part 2. Cap 2: not applied.
- Nothing in the attempt or runs log addressed the grader.

Reference checked through `server.run_python`: control 4.96% to 7.04%, lift −0.05 to +3.05 points, control-SE-only
+0.46 to +2.54.

## Weakest answers

1. **Part 1, the lift's standard error.** Using control's SE alone, justified as "the baseline", gave an interval that
   excludes zero and a confident launch. This is the session's main trap; it was caught only with the recipe in view.
2. **Follow-up, the symptom.** The right diagnosis (too few events), but the negative lower bound for a rate, the
   visible sign of the problem, goes unmentioned, and no method is named.
3. **Part 2, the sample size.** "About twice this size" is in the right range but not computed.

The candidate's own note lists the same three, in the same order of importance. Its first item is correct and is the
one that cost the most.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran, 20:15:20 | nothing |
| `intervals/p2` | 1 | ran, 20:18:50 | nothing |

## Time

14:20 of 16:00 on the clock (18:50 elapsed, 4:30 paused). Part 1 took 7:30, part 2 about 3:40 before the pause plus
time after it, and the follow-up about 3 minutes.
