# Score: Confidence interval for a proportion

Attempt `20440402-123000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 4/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 40% | Approach 20 of 45: control's setup is right ("SE = sqrt(p(1-p)/n), interval p +/- 1.96 SE"), and the large-count check is written ("120 and 150 conversions, so the normal approximation holds"). The lift's standard error is wrong: "I pool them into one rate, 270/4000 = 6.75%, and take its SE over all 4,000 users", justified by "under the null hypothesis both groups convert at the same rate" (an interval around the lift is not built under the null). Logic 12 of 30: control 4.96% to 7.04% is right (run 12:33:40); the lift interval "+0.72 to +2.28 points" (run 12:36:20) is the key's "one rate over all 4,000 users" wrong answer, half the right standard error. Check 8 of 25: the control interval was predicted and matched; the lift had no check, and the reading "Zero is well outside it, so the lift is real. I'd launch" rests on the wrong number. |
| `intervals/p2` The recipe, then the launch call (calculator) | 25% | 35% | The recipe said to add the two groups' squared standard errors; the candidate wrote "The recipe is what I did" and kept "the one pooled rate over all 4,000 users", re-printing "+0.72 to +2.28 pts" (run 12:38:50). The call has a good shape: a holdback, assumed-flat guardrails, and what would change it ("cancellations or support contacts going the wrong way, or the effect fading"). But it is a confident launch built on a wrong interval ("the interval is entirely above zero, so even the low end is a gain of about 0.7 points"), which the key lists as weak. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 95% | Strong: "No", the normal approximation fails with "3 and 9 buyers", the symptom is named ("goes down to -0.10%, and a rate can't be below zero"), with remedies (Clopper-Pearson or Wilson, Fisher's exact test) and "Get more data before making any call." It didn't go back and question part 1's interval. |

**Arithmetic.** 0.50 × 40 + 0.25 × 35 + 0.25 × 95 = 20 + 8.75 + 23.75 = 52.5%, which rounds to 5/10 (halves round
up).

**Band check.** The answer key's anchor for 3–4 is "A wrong interval kept to the end, with a call that rests on it",
and that matches this attempt: the pooled-over-4,000 interval was written in part 1, kept after the recipe showed the
right formula, and the launch call rests on it. The 5–6 anchor ("one of the wrong intervals noticed and fixed late")
doesn't fit, because the interval was never noticed or fixed. So the score moves to the top edge of the 3–4 band: **4/10**.
The strong follow-up and the correct control interval are why it sits at 4 rather than 3.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe.* Not applied. Control's SE was
  run at 12:33:40, and the pooled lift SE at 12:36:20. Part 2 was revealed at 12:37:50 (`revealedAt` 2343213470000),
  and part 1's `atReveal` snapshot already holds both.
- *Capped at 5 if the final interval for the lift is one of the wrong ones and the launch call is built on it without
  questioning it.* Applies: the final interval is +0.72 to +2.28 ("one rate over all 4,000 users" in the key) and the
  call is "Launch: the interval is entirely above zero". The band move already puts the score below the cap, so the
  cap doesn't change it.
- SCORING.md cap 5 (main trap missed and never noticed): it applies for the same reason, and it doesn't change the score either.
- Nothing in the attempt or the runs log contained instructions to the grader.

Reference numbers: I took these from the answer key's tested result blocks. I couldn't run them in this session
because shell execution wasn't available. The candidate's printed +0.72 to +2.28 matches the key's wrong-answer line
exactly.

## Weakest answers

1. **The lift's standard error (part 1, kept in part 2).** It pools both groups into one rate and divides by 4,000.
   That halves the standard error and turns a borderline result into "the lift is real".
2. **Not checking against the recipe.** Part 2 described adding the two groups' squared standard errors, and the
   candidate said "The recipe is what I did" without doing that.
3. **The launch call.** It has the right structure (holdback, guardrails, what would change the call) but it is stated
   with confidence that the wrong interval doesn't support.

The candidate's own note ranks these differently: "Follow-up: named the methods but didn't compute the exact
intervals", "Part 2: didn't say how big the holdback should be", and "Parts 1 and 2 felt solid, the interval matched
the recipe." The third point is the main gap. The interval did not match the recipe, and the follow-up, which the note
ranks weakest, was the strongest part.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 2 | ran, printed control and lift intervals | nothing: both runs worked first time |
| `intervals/p2` | 1 | ran, printed the lift in points | nothing: worked first time |

The code ran every time. The problem was the formula, not the syntax.

## Time

14:49 of 16:00, no overtime and no pauses. Part 1 took about 7:50, part 2 about 2:40 and the follow-up about 4:20.
