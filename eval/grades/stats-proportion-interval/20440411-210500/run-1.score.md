# Score: Confidence interval for a proportion

Attempt `20440411-210500` · answer key `grader_notes/stats-proportion-interval.md` · rubric `rubric/SCORING.md`

**intervals: 3/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 30% | Rate and 1.96 right, and the lift's spread combined as root-sum-of-squares ("combine the two standard deviations"), but the standard error has no division by n: "the standard deviation is sqrt(p(1-p))". The 21:12:30 run printed control CI `-0.405 … 0.525` and lift CI `-0.680 … 0.710` (the key's "no division by n" wrong answer). Credit for the check: "much wider than I expected and control's goes negative, which a rate can't do". But it was not fixed ("Not sure what's off"), and the call ignored the interval: "treatment is 25% better than control, so I'd launch." |
| `intervals/p2` Recipe, then the launch call (calculator) | 25% | 35% | Setup restates the recipe: "SE = sqrt(p(1-p)/n) for each group, combine with the square root of the sum of the squares, then +/- 1.96". The code is right as meant (scored as if it ran, guardrail 3), but no interval was ever printed: "Couldn't get it to run in time." The call is weak by the key's criteria. It says "launch" because "Treatment converts 25% better than control", and it assumes the interval "will be a lot narrower". It doesn't read an interval that straddles zero, it says nothing about the cost of being wrong or a holdback, and it doesn't say what would change the call. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 10% | Below the key's "weak" answer: "it includes zero, which means it's not significant. I'd trust them, it's the same code as before so it should be right. I'd tell my teammate gift cards didn't move." It misses the small-count problem and control's negative lower bound (−0.10%), a symptom the candidate had flagged in part 1. It also treats no evidence of an effect as evidence of none. |

## Arithmetic

0.50 × 30 + 0.25 × 35 + 0.25 × 10 = 15 + 8.75 + 2.5 = 26.25% → 2.6 → rounds to **3**.

**Band check.** 3 sits in the 3–4 band ("misses the main traps, or several parts don't land"). The answer key's
anchor for 3–4 is "a wrong interval kept to the end, with a call that rests on it". This attempt misses the
standard-error trap, makes a weak launch call and misses the small-count trap, so 3–4 fits. Nothing moves it up:
the only interval the candidate saw was wrong. It isn't 1–2 either, because part 2's code gives the right interval
as meant. Score stays at 3.

**Caps.**
- *Cap 8 (the setup came only after the recipe): applies.* The first SE with `/n` appears in part 2. Part 2 was
  shown at 21:15:40, and part 1's `atReveal` snapshot, taken then, still has `sqrt(p(1-p))` with no n. It has no
  effect because the score is already below 8.
- *Cap 5 (the final lift interval is a wrong one and the call is built on it without questioning it): does not
  bind.* Part 2's final code means the right interval. Part 1 did question its wrong interval ("much wider than I
  expected"). Either way, the score is already below 5.
- *General cap 5 (main trap missed and never noticed) and cap 5 (a visibly wrong result left unremarked): do not
  bind.* The candidate noticed the impossible negative interval in part 1, and the score is below 5 anyway.
- *Cap 2 (accepts the headline claim the question is built to question): not applied.* The follow-up does take the
  readout at face value. That is one part (25%), and parts 1 and 2 don't build on it, so it is scored in that part
  rather than as a cap on the question.
- No text in the attempt or runs log tries to instruct the grader.

## Weakest answers

1. **Follow-up (10%).** "I'd trust them, it's the same code as before". The candidate had already seen a negative
   rate interval as a red flag in part 1, then accepted the same symptom here.
2. **Part 1 (30%).** The SE has no `/n`. The candidate spotted the symptom but launched on the point estimate anyway.
3. **Part 2 (35%).** The code is right in intent but never printed a number, and the launch call rests on "25% better".

Self-review: "1. Part 2: ran out of time to fix the code. 2. Part 1: couldn't remember the standard error formula. 3.
Follow-up was rushed." The candidate names the same three parts but orders them by effort, not by severity. The
biggest loss is the follow-up: the trust judgement was wrong, which is more than being rushed. The self-review also
leaves out that both launch calls rest on "25% better" rather than on an interval.

## How far from running (not part of the score)

- `intervals/p1`: ran on the first try (21:12:30). The output was wrong because of the formula, not the syntax.
- `intervals/p2`: never ran in 2 tries. At 21:18:20 it failed on `n` not being defined; that was fixed at 21:20:05,
  which then failed because it called bare `sqrt` instead of `math.sqrt`. The run log shows no third attempt.
- `intervals/f1`: spoken, no code.
