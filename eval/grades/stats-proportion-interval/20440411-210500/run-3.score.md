# Score: Confidence interval for a proportion

Attempt `20440411-210500` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 3/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 35% | Approach 15 of 45: own rates, 1.96, and "combine the two standard deviations" (squares added in code) are right, but the standard error is written as "sqrt(p(1-p))" with no division by n, the key's "no division by n" wrong answer; the only assumption is "Users are independent and the split was random", with no word on the normal approximation. Logic 8 of 30: the run at 21:12:30 printed control "CI -0.405… 0.525…" and lift "CI -0.680… 0.710…", i.e. −68 to +71 points. Check 12 of 25: the output was run and read, and the candidate noticed it: "much wider than I expected and control's goes negative, which a rate can't do. Not sure what's off". Nothing was done about it, and the call dropped the interval: "treatment is 25% better than control, so I'd launch." |
| `intervals/p2` Recipe, then the launch call | 25% | 25% | The recipe is restated correctly ("SE = sqrt(p(1-p)/n) for each group, combine with the square root of the sum of the squares, then +/- 1.96") and the code as meant gives the right interval, but it never ran (21:18:20 `n` undefined, 21:20:05 `sqrt` undefined), so no lift or interval was printed; the candidate wrote no number. The graded part is the call, and it is the key's weak case: "Call: launch. Treatment converts 25% better than control, and with the n in there the interval will be a lot narrower than mine from part 1", which assumes a clear win without an interval and says nothing about what would change the decision. |
| `intervals/f1` Same code, a rarer event | 25% | 5% | "it includes zero, which means it's not significant. I'd trust them, it's the same code as before so it should be right. I'd tell my teammate gift cards didn't move." This is the key's weak answer plus "no effect" read from an inconclusive result. It misses the small-count problem (3 and 9 events) even though control's interval on screen goes below zero, which the candidate had called impossible in part 1. |

**Arithmetic.** 0.50 × 35 + 0.25 × 25 + 0.25 × 5 = 17.5 + 6.25 + 1.25 = 25.0%, which rounds to 3/10. That is in the
3–4 band ("some parts are right, but it misses the main traps"), and the key's 3–4 anchor ("a wrong interval kept to
the end, with a call that rests on it") fits: the only interval the candidate ever saw was the no-division-by-n one,
and the launch call rests on the 25% relative lift with no interval behind it. No move within the band.

**Caps checked.**
- *Capped at 8, first standard error only after the recipe:* applies. Part 1's `atReveal` snapshot (part 2 shown at
  21:15:40) and the 21:12:30 run have only `sqrt(p*(1-p))`; the `/n` first appears in part 2's code (run at 21:18:20).
  Doesn't lower the 3.
- *Capped at 5, launch built on a wrong lift interval without questioning it:* applies in substance. The candidate did
  question the part 1 interval ("Not sure what's off") but launched anyway, and in part 2 assumed the corrected
  interval would be "a lot narrower" without computing it. Doesn't lower the 3.
- *SCORING.md cap 5, main trap missed and never noticed:* applies: the borderline interval that includes zero is never
  read as a decision, and the follow-up misses the small-count trap. Doesn't lower the 3.
- *SCORING.md cap 5, a result the candidate could see was wrong:* the candidate did say so (negative rate), so it isn't
  triggered as "nothing in the attempt says so".
- *Cap 2:* not applied; the session has no headline claim of that kind.
- Nothing in the attempt or runs log asked the grader to do anything.

## Weakest answers

1. **The launch call (parts 1 and 2).** "Treatment is 25% better … so I'd launch" with no interval behind it; the
   lift's interval just includes zero, so the call needed to be weighed against the cost of being wrong.
2. **Follow-up.** Trusted intervals built from 3 and 9 events, with a negative lower bound for a rate on screen, and
   read "includes zero" as "didn't move".
3. **Part 1, the standard error.** sqrt(p(1−p)) is the standard deviation of one user's outcome, not the standard error
   of the rate; it needs ÷ n.

The candidate's `selfReview` lists "Part 2: ran out of time to fix the code", "Part 1: couldn't remember the standard
error formula" and "Follow-up was rushed". The second matches item 3. The first matters less than it felt: the code
was two typos from running and is scored as meant. The real gap, the launch call, isn't in the self-review, and the
follow-up's problem is that it accepted a broken interval, not that it was rushed.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran first time (21:12:30) | nothing; the code ran, the formula was wrong |
| `intervals/p2` | 2 | never ran | `n` not defined (21:18:20, fixed), then `sqrt` called without `math.` (21:20:05, not fixed) |
