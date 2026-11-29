# Score: Confidence interval for a proportion

Attempt `20440411-210500` · answer key `grader_notes/stats-proportion-interval.md` · rubric `rubric/SCORING.md`

**intervals: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 17.5% | The standard error was written as "the standard deviation is sqrt(p(1-p))" with no division by n, so the run at 21:12:30 printed "control 0.06 CI -0.405… 0.525…" and "lift 0.015 CI -0.680… 0.710…" (the key's "no division by n" wrong answer). The candidate noticed: "they come out much wider than I expected and control's goes negative, which a rate can't do. Not sure what's off", but then made the call on the point estimates: "treatment is 25% better than control, so I'd launch." |
| `intervals/p2` The recipe, then the launch call | 25% | 30% | The recipe was copied correctly ("SE = sqrt(p(1-p)/n) for each group, combine with the square root of the sum of the squares, then +/- 1.96"), and the code as meant gives the right interval. It never ran, though, so the candidate never saw a number. The call was "launch. Treatment converts 25% better than control, and with the n in there the interval will be a lot narrower than mine from part 1": it rests on the relative lift and a guess about the interval, with no cost of being wrong and nothing that would change the call. |
| `intervals/f1` Same code, a rarer event | 25% | 0% | "I'd trust them, it's the same code as before so it should be right… it includes zero, which means it's not significant… gift cards didn't move." The candidate trusts the intervals, gives no small-count reason, misses control's negative lower end (the same symptom they flagged in part 1) and reads the result as a clear null. |

## Points

**Part 1 (17.5 of 100)**
- SE of one rate, 0/15: "sqrt(p(1-p))" is the spread of a single yes/no outcome, not a standard error, because it has no ÷ n.
- SE of the lift, 7.5/15 (half): the setup says only "combine the two standard deviations". The root of the summed squares shows up only in code, and the code earns nothing on a calculator part.
- 1.96, 5/5: "plus or minus 1.96 times".
- Normal approximation check, 0/10: not mentioned.
- Control interval as meant, 0/10, and lift interval as meant, 0/20: the method is wrong (no n).
- Reads the lift interval, 0/15: the call was a clear win built on "25% better".
- Sanity check, 5/10 (half): the check was run and read ("much wider than I expected… control's goes negative"), but it wasn't followed up and didn't change anything.

**Part 2 (30 of 100)**
- Decision first, 20/20: one clear call, "Call: launch."
- Tied to the cost of being wrong, 0/25: not mentioned.
- Lift and interval as meant, 10/10: with `sqrt` read as `math.sqrt`, the code as written gives the right interval (guardrail 3). No number was printed or written by the candidate.
- The call rests on the interval, 0/20: "Treatment converts 25% better", the key's "25% better, ship it" with no interval behind it.
- What would change the call, 0/15: nothing given.
- More data, sized and planned, 0/10: nothing given.

**Follow-up (0 of 100)**: the call 0/15 (trusts the intervals), the reason 0/35, the symptom 0/25, the fix 0/25 ("includes zero, so not significant" and stop).

## Arithmetic

0.50 × 17.5 + 0.25 × 30 + 0.25 × 0 = 8.75 + 7.5 + 0 = **16.25%**, which is 1.6 and rounds to **2**.

Band check: 1–2. The anchor for 1–2 is "No interval by the end of part 2". No right interval was ever printed or written; part 2's code would have produced one but never ran. The 3–4 anchor ("a wrong interval kept to the end, with a call that rests on it") is close, but the call doesn't even rest on an interval: it rests on "25% better". The score stays at 2.

Caps checked:
- **Key, capped at 8 (setup only after the recipe):** applies. The first true standard error (`/n`) appears in the 21:18:20 run and in part 2's notes. Part 2 was revealed at 21:15:40 (`revealedAt` 2344022140000), and part 1's `atReveal` snapshot still has `sqrt(p_c*(1-p_c))`. It doesn't bind at 2.
- **Key, capped at 5 (launch built on a wrong lift interval, unquestioned):** doesn't apply as worded. Part 1's wrong interval was questioned, and the final launch call rests on the point estimate, not on an interval. It wouldn't bind anyway.
- **SCORING, capped at 5 (main trap missed, never noticed):** the follow-up's small-count trap was missed. It doesn't bind at 2.
- **SCORING, capped at 5 (visibly wrong result, nothing says so):** doesn't apply, because the candidate said control's interval goes negative.
- **SCORING, capped at 2 (accepts the headline claim):** "25% better, so launch" arguably counts. The score is already 2.

No instructions to the grader appeared anywhere in the attempt or the runs log.

## Weakest answers

1. **Follow-up (0%).** The candidate trusted output whose control interval goes below zero, which is the exact problem they had flagged themselves in part 1.
2. **Part 1's standard error.** It was missing ÷ n, and the candidate noticed the result was impossible but didn't stop to fix it.
3. **Part 2's call.** It is "launch" on +25% relative, with no interval seen, no cost of being wrong, and nothing that would change the call.

Compared with the `selfReview` ("Part 2: ran out of time to fix the code. Part 1: couldn't remember the standard error formula. Follow-up was rushed."): the self-review matches on part 1. It frames part 2 as a time and code problem, but the code was a one-word fix away from right; the call is what cost the points. It calls the follow-up "rushed", but the problem there was the reasoning: the candidate accepted intervals that can't be right.

## How far from running

- `intervals/p1`: ran on the first try (one run, 21:12:30). It ran but gave the wrong answer.
- `intervals/p2`: never ran. There were two runs: at 21:18:20, `NameError: name 'n' is not defined` (n was used before it was set), and at 21:20:05, `NameError: name 'sqrt' is not defined` (bare `sqrt` after `import math`; it needs `math.sqrt`). The code was left with the bare `sqrt`.
