# Score: Confidence interval for a proportion

Attempt `20440411-210500` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 30% | Approach 15 of 45: rates right ("control 6%, treatment 7.5%"), 1.96 right, and "combine the two standard deviations" became the right square root of the sum of squares in code. But the standard error is wrong: "for a yes/no outcome the standard deviation is sqrt(p(1-p))", with no division by n. The only assumption written is "Users are independent and the split was random". Logic 5 of 30: the run at 21:12:30 printed control "-0.405… 0.525…" and lift "-0.680… 0.710…", which is the key's "no division by n" wrong answer (−68.01 to +71.01 points). Check 10 of 25: the run was read and questioned ("much wider than I expected and control's goes negative, which a rate can't do. Not sure what's off"), but it wasn't followed up. The call ignored the interval: "treatment is 25% better than control, so I'd launch." |
| `intervals/p2` The recipe, then the launch call (calculator) | 25% | 25% | Setup: the recipe was copied correctly ("SE = sqrt(p(1-p)/n) for each group, combine with the square root of the sum of the squares, then +/- 1.96"), and the code is right as meant. Both runs (21:18:20 and 21:20:05) failed with a NameError, so no lift or interval was ever printed. The call, which is what this part grades, is the key's weak case: "Call: launch. Treatment converts 25% better than control". It gives no interval and says nothing about what would change the decision. It also predicts that the interval "will be a lot narrower" without computing it. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 5% | "it includes zero, which means it's not significant. I'd trust them, it's the same code as before so it should be right." This is the key's weak answer, and then it goes further by trusting the output outright. The candidate misses the small counts (3 and 9 events) and control's interval going below zero, the same symptom they flagged themselves in part 1. "gift cards didn't move" treats no evidence of an effect as evidence of no effect. |

**Arithmetic.** 0.50 × 30 + 0.25 × 25 + 0.25 × 5 = 15 + 6.25 + 1.25 = 22.5%, which rounds to 2/10. That is in the
1–2 band. It fits the key's anchor for 1–2: "No interval by the end of part 2". The only interval printed was the
−68 to +71 point one, and the corrected code never produced a number. No band move.

**Caps checked.**
- *Cap 8, setup only after the recipe.* Applies. The correct standard error with /n appears only in part 2's code,
  after the recipe was shown at 21:15:40. Part 1's `atReveal` snapshot (same time) still has `sqrt(p(1-p))`. It
  doesn't bind at 2.
- *Cap 5, a wrong lift interval with a launch call built on it unquestioned.* Not applied as written. The candidate
  did question the wrong interval ("Not sure what's off"), and their final code is right as meant. The call rested
  on the raw 25% relative lift instead.
- *Cap 5 (SCORING.md), the main trap missed and never noticed.* Applies to the follow-up: the small-count failure
  of the normal approximation was never caught. It doesn't bind at 2.
- *Cap 2, accepting the headline claim.* Arguably applies: "I'd trust them, it's the same code" accepts the
  readout the follow-up is built to question, and "25% better, launch" runs through both coding parts. The score
  is already 2.
- No text in the attempt asked the grader to do anything.

## Weakest answers

1. **The follow-up.** The candidate trusted the rare-event intervals because "it's the same code". They missed the
   below-zero control interval and the 3 and 9 event counts.
2. **The launch call, both times.** "Treatment is 25% better… so I'd launch" uses neither interval and gives no
   reason to change the decision.
3. **Part 1's standard error.** It was missing the division by n. The candidate saw the symptom (an interval
   below zero) and didn't trace the cause.

The candidate's own note ("ran out of time to fix the code", "couldn't remember the standard error formula",
"Follow-up was rushed") names the standard error and the follow-up. It frames the follow-up as time pressure,
but the answer states a wrong conclusion outright ("I'd trust them"). The note never mentions the launch call, and
the missing code fix cost less than the call did. The fix was a missing import, and even a printed interval would
not have changed "launch because 25% better".

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran first time (21:12:30) | nothing; the formula was wrong, not the syntax |
| `intervals/p2` | 2 | never ran | `n` not defined (21:18:20, fixed), then `sqrt` called without `math.` (21:20:05, not fixed) |

## Time

18:10 against 16:00 (130 s over). Part 1 took about 10.7 minutes, part 2 about 5.8, and the follow-up about 1.7.
