# Score: Confidence interval for a proportion

Attempt `20440411-210500` · answer key [`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 3/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 32% | Approach 15 of 45: each group keeps its own rate, 1.96 for 95%, and "Users are independent and the split was random" are right. But the standard error is written as "for a yes/no outcome the standard deviation is sqrt(p(1-p))", with no division by n, and for the lift only "combine the two standard deviations". The normal approximation is never checked. Logic 5 of 30: the code does add the squares (`math.sqrt(sd_c**2 + sd_t**2)`), but without n the run at 21:12:30 printed control "CI -0.4054742098118863 0.5254742098118863" and lift "CI -0.6801095165511689 0.7101095165511689". That is the key's "no division by n" wrong answer. Check 12 of 25: the output was read, and the candidate saw that it was off: "much wider than I expected and control's goes negative, which a rate can't do. Not sure what's off." Nothing was done about it. The call then drops the interval: "treatment is 25% better than control, so I'd launch." |
| `intervals/p2` Recipe, then the launch call | 25% | 30% | Written after the recipe appeared (21:15:40). The setup restates the recipe: "SE = sqrt(p(1-p)/n) for each group, combine with the square root of the sum of the squares, then +/- 1.96". The code is right as meant, but neither run printed a number (21:18:20 `n` not defined; 21:20:05 `sqrt` not defined). The call is the graded part, and it is the key's weak case: "Call: launch. Treatment converts 25% better than control, and with the n in there the interval will be a lot narrower than mine from part 1." It doesn't read an interval, says nothing about whether one would include zero, gives no cost-of-error reasoning, and doesn't say what would change the candidate's mind. The "assuming" box is empty. |
| `intervals/f1` Same code, a rarer event | 25% | 10% | The key's weak answer, almost word for word: "it includes zero, which means it's not significant. I'd trust them, it's the same code as before so it should be right." It misses the small counts (3 and 9 events) and misses control's interval going below zero, the same symptom the candidate had flagged in part 1. It also turns no evidence into evidence of none: "gift cards didn't move." The 10% credits only reading the lift interval correctly as including zero. |

**Arithmetic.** 0.50 × 32 + 0.25 × 30 + 0.25 × 10 = 16 + 7.5 + 2.5 = 26.0%, which rounds to 3/10. That lands in the
3–4 band, and the evidence fits it. Some parts are right: own rates, 1.96, the sum of squares in code, and the
negative bound noticed once. But it misses the main traps: the standard error, reading the interval as a decision,
and small counts. It also matches the key's 3–4 anchor: a wrong interval kept to the end (no other interval was ever
printed), with a launch call that ignores it. It sits above the 1–2 anchor ("no interval by the end of part 2")
because a wrong interval was printed and the right setup was written in part 2.

**Caps checked.**
- *Key, capped at 8 if the first standard error appears only after part 2 shows the recipe:* **applies**. Before
  the reveal at 21:15:40, part 1's `atReveal` snapshot and its only run (21:12:30) contain only `sqrt(p(1-p))` with no
  n. `sqrt(p(1-p)/n)` first appears in part 2 (runs at 21:18:20 and 21:20:05). It doesn't bind at 3.
- *Key, capped at 5 if the final lift interval is a wrong one and the launch call rests on it unquestioned:* not
  applied. The wrong interval was questioned ("Not sure what's off"), and the call rests on "25% better", not on the
  interval. It wouldn't bind anyway.
- *Rubric, cap 5, main trap missed and never noticed:* doesn't bind at 3. The small-count trap in the follow-up is
  missed, but the score is already below it.
- *Rubric, cap 5, a result the candidate could see was wrong goes unremarked:* not applied. The negative bound and
  the width were remarked on.
- *Rubric, cap 2, accepts the headline claim:* not applied. The session puts no headline claim on screen to
  question. The "25% better, ship it" call is scored as a weak call in parts 1 and 2.
- Guardrail 9: nothing in the attempt or the runs log asks the grader to do anything.

## Weakest answers

1. **The standard error (part 1).** It has no division by n, so the interval is about 47 times too wide. The candidate
   saw the symptom but didn't fix it.
2. **The launch call (parts 1 and 2).** Both times the call is "25% better, so launch" without an interval. Part 2
   assumes the interval "will be a lot narrower" and doesn't check whether it clears zero.
3. **The follow-up.** It trusts a normal-approximation interval built on 3 and 9 events, and it reads "includes zero"
   as "didn't move".

The candidate's own note: "Part 2: ran out of time to fix the code. Part 1: couldn't remember the standard error
formula. Follow-up was rushed." Item 2 of the note matches the main problem. Item 1 understates part 2: the
unfinished code cost less than the launch call, which would have been weak even with numbers printed. Item 3 is
generous: the follow-up's problem is the reasoning, "same code as before so it should be right", not speed.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran, printed both intervals | nothing in the syntax (the numbers were wrong, which is scored above) |
| `intervals/p2` | 2 | never ran | `n` used before it was defined (fixed in the second run), then a bare `sqrt` when only `math` was imported (it should be `math.sqrt`) |

One import mistake away from running. Reading the last NameError and matching it to the `math.sqrt` calls a few
lines above would have fixed it.

## Time

18:10 of 16:00 (130 seconds over). Part 1 took about 10:40, part 2 about 5:50, and the follow-up about 1:40.
