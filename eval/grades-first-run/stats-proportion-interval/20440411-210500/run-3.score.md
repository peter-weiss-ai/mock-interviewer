# Score: Confidence interval for a proportion

Attempt `20440411-210500` · answer key [`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**intervals: 3/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 30% | Setup partly right: own rates ("control 6%, treatment 7.5%"), 1.96, and in code the square root of the sum of squares. But the error is "the standard deviation is sqrt(p(1-p))" with no division by n, the key's "no division by n" wrong answer. The run at 21:12:30 printed a lift CI of "-0.68... 0.71" (in proportions). The check box spots the symptom ("much wider than I expected and control's goes negative, which a rate can't do. Not sure what's off") but leaves it unfixed and calls the launch on the point estimate: "treatment is 25% better than control, so I'd launch." Approach about 15 of 45, logic 5 of 30, check 10 of 25 (run, read, and the problem flagged but not acted on). |
| `intervals/p2` Recipe, then the call | 25% | 40% | After the recipe appeared (21:15:40), the code adds `/n` and the sum of squares. It is right as meant, and per guardrail 3 it is scored as if it ran, but it never printed a number (runs at 21:18:20 and 21:20:05 both failed). The graded part is the call, and it is weak: "Call: launch. Treatment converts 25% better than control, and with the n in there the interval will be a lot narrower than mine". That is "25% better, ship it" resting on an interval the candidate never saw, with no mention of whether it clears zero, of the cost of being wrong, or of what would change the call. |
| `intervals/f1` Rarer event | 25% | 5% | "I'd trust them, it's the same code as before so it should be right … gift cards didn't move." This is the key's weak answer and worse: it trusts the output, misses the small-count problem (3 and 9 events), misses control's interval going below zero (the same symptom the candidate flagged in part 1), and reads "includes zero" as "no effect". |

**Arithmetic.** 0.50 × 30 + 0.25 × 40 + 0.25 × 5 = 15 + 10 + 1.25 = 26.25%, which rounds to 3/10. That is in the 3–4 band ("some parts are right, but it misses the main traps"): the part 2 setup is right, but the cold standard error, the launch call and the small-count trap all miss. It also matches the key's 3–4 anchor ("a wrong interval kept to the end, with a call that rests on it"), since the only interval the candidate ever saw is part 1's wrong one and both launch calls rest on the point estimate. No band move is needed.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after the recipe:* applies. The `/n` first appears in part 2's code. Part 1's `atReveal` snapshot (taken at 21:15:40) and the 21:12:30 run both have `sqrt(p*(1-p))` with no n. It doesn't bind, because the score is below 8.
- *Capped at 5 if the final lift interval is a wrong one and the call is built on it:* the final code is right as meant, but no interval from it was ever seen. The part 1 call was made on the rates alongside a wrong interval the candidate didn't trust. The cap doesn't bind either way, because the score is below 5.
- *SCORING.md cap at 5, main trap missed and never noticed:* the follow-up's small-count trap is missed. It doesn't bind.
- *SCORING.md cap at 2, accepts the headline claim:* not applied. The candidate didn't accept the gift-card readout as a finding about the change; they read it as "didn't move". That is a misreading, but the rest of the session doesn't build on it.
- Nothing in the attempt or the runs log gives instructions to the grader.

## Weakest answers

1. **Follow-up, trusting the rare-event intervals.** "Same code … should be right", even though control's interval goes negative, which the candidate had called impossible in part 1.
2. **Part 1, the standard error without n.** The candidate saw the interval was implausible and didn't fix it.
3. **Both launch calls.** Both are "25% better, so launch", with no interval behind them and nothing that would change the call.

The candidate's self-review puts "Part 2: ran out of time to fix the code" first. That is the least costly gap: the code is right as meant and two characters (`math.`) from running. They rank the follow-up last as "rushed", but it is the weakest answer, because it contradicts their own part 1 check. "Couldn't remember the standard error formula" is accurate.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran first try (wrong formula: no `/n`) | nothing syntactic |
| `intervals/p2` | 2 | never ran | first `n` was undefined (fixed), then `sqrt` was called without `math.` (`NameError`, not fixed) |

## Time

18:10 of 16:00 (2:10 over). Part 1 took about 10:40, part 2 about 5:50, the follow-up about 1:40.
