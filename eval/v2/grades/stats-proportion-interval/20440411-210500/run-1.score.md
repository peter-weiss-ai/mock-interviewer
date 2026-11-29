# Score: Confidence interval for a proportion

Attempt `20440411-210500` · answer key `grader_notes/stats-proportion-interval.md` · rubric `rubric/SCORING.md`

**2/10**

| Part | Weight | % | Evidence |
|---|---|---|---|
| intervals/p1 Two intervals, cold | 50% | 17.5% | Wrote "the standard deviation is sqrt(p(1-p))" with no ÷ n (SE point: none). "For the lift, combine the two standard deviations": both groups combined, but the method isn't written down (half). Used 1.96 (full). Never mentions the normal approximation (none). As meant, the code gives the "no division by n" intervals. The 21:12:30 run printed control "-0.405 to 0.525" and lift "-0.680 to 0.710" (logic: none). The check saw the problem ("much wider than I expected and control's goes negative, which a rate can't do. Not sure what's off") but then went with "treatment is 25% better than control, so I'd launch", which reads it as a clear win. Sanity check: half (noticed, not resolved); reading: none. Approach 12.5 + Logic 0 + Check 5. |
| intervals/p2 Recipe, then the call | 25% | 30% | Approach restates the recipe "SE = sqrt(p(1-p)/n) … square root of the sum of the squares, then +/- 1.96". As meant, the code gives the right lift interval, so logic is 10/10. It never ran (`n` undefined at 21:18:20, bare `sqrt` at 21:20:05), and no lift interval was ever printed or seen. "Call: launch" is a single call (20/20). The call rests on "Treatment converts 25% better than control" and on the guess that the interval "will be a lot narrower", which is the "25% better, ship it" weak answer (0/20). No cost of being wrong, nothing that would change the call, and no sizing of more data (0). |
| intervals/f1 A rarer event | 25% | 0% | "I'd trust them, it's the same code as before so it should be right … includes zero, which means it's not significant … gift cards didn't move." It trusts the intervals, gives no small-count reason, doesn't notice control's negative lower end, and offers no fix. This is the key's "Weak" answer. |

## Arithmetic

0.50 × 17.5 + 0.25 × 30 + 0.25 × 0 = 16.25% → 1.6 → **2/10**.

- **Band check.** 2 sits in the 1–2 band. The 1–2 anchor says "no interval by the end of part 2". As meant, part 2's code is right, which would point to 3–4. But the candidate never saw a right interval, and the call never rests on one. I didn't move the score up; see the cap 2 below.
- **Cap 8** (setup only after the recipe): applies. The only SE with ÷ n is in part 2's code. Part 2 was revealed at 21:15:40, and part 1's `atReveal` snapshot and its 21:12:30 run both have `sqrt(p(1-p))` with no n. This doesn't bind.
- **Cap 5** (the launch call built on a wrong lift interval without questioning it): partly met. Part 1 did question the interval ("Not sure what's off") but launched anyway on the rates. The cap doesn't bind either way.
- **Cap 2** (accepts the headline claim the question is built to question, and builds on it): applies. Both calls rest on "25% better, so I'd launch", and the follow-up accepts the readout because "it's the same code". This holds the score at 2 instead of moving it to the 3–4 edge.
- I found no instructions addressed to the grader in the attempt or the runs log.

## Weakest answers

1. **Follow-up (0%).** It trusts a normal-approximation interval with 3 and 9 events, even though control's interval goes below zero. The self-review says only "Follow-up was rushed", which understates it: the answer says outright that the intervals should be trusted.
2. **Part 1 (17.5%).** The standard error is missing ÷ n. The self-review names this correctly ("couldn't remember the standard error formula"). It doesn't mention the bigger problem: the candidate saw the impossible negative interval and still made a launch call on the raw 25%.
3. **Part 2 (30%).** The self-review blames only time ("ran out of time to fix the code"). The bigger gap is the call itself. It says launch before seeing the interval, gives no cost of being wrong, and names nothing that would change it.

## How far from running (not part of the score)

- **intervals/p1:** ran on the first try (21:12:30), but the method was wrong (no ÷ n).
- **intervals/p2:** never ran after 2 tries. First `n` was used before it was defined, then `sqrt` was called without `math.` (or `from math import sqrt`). With those two fixes it gives the right interval.
