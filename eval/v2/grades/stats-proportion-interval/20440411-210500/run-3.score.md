# Score: Confidence interval for a proportion

Attempt `stats-proportion-interval/20440411-210500`, scored against `grader_notes/stats-proportion-interval.md` and `rubric/SCORING.md`.

**intervals: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 17.5% | The setup gives "the standard deviation is sqrt(p(1-p))" with no division by n, so the run at 21:12:30 prints control "CI -0.405… 0.525…" and lift "CI -0.680… 0.710…". The check notices the result is off ("much wider than I expected and control's goes negative, which a rate can't do. Not sure what's off") but then decides on the rates anyway: "treatment is 25% better than control, so I'd launch." |
| `intervals/p2` Recipe, then the call | 25% | 25% | Restates the recipe ("SE = sqrt(p(1-p)/n) for each group, combine with the square root of the sum of the squares, then +/- 1.96"). Neither run worked (21:18:20 `n` not defined; 21:20:05 `sqrt` not defined), so no interval was ever printed. The call is "launch. Treatment converts 25% better than control, and with the n in there the interval will be a lot narrower than mine". It gives no cost of being wrong, no condition that would change the call, and no sizing. |
| `intervals/f1` Rarer event | 25% | 0% | "it's not significant. I'd trust them, it's the same code as before so it should be right. I'd tell my teammate gift cards didn't move." The candidate trusts the intervals, gives no reason tied to the 3 and 9 events, doesn't notice that control's interval goes below zero, and offers no fix. |

## Arithmetic

**Part 1 points (scored on the setup):**
- SE of one rate: 0/15. sqrt(p(1−p)) is the standard deviation of one user's outcome, not a standard error.
- SE of the lift: 7.5/15, half credit. The setup says only "combine the two standard deviations"; the square-and-add appears in the code only.
- 1.96: 5/5.
- Normal-approximation check: 0/10.
- Control interval: 0/10, wrong method.
- Lift interval: 0/20. The interval is the key's "no division by n" wrong answer.
- Reading the interval: 0/15. The candidate makes a clear launch call on the rates.
- Sanity check: 5/25 → 5/10, half credit. The candidate ran the code, saw the negative end and said it was wrong, but never acted on it.
- Total: 17.5/100.

**Part 2 points:**
- Decision first: 20/20 ("Call: launch").
- Cost of being wrong: 0/25.
- Lift and interval: 5/10, half credit. The method is restated correctly but no number was printed, and per guardrail 2 none is supplied for the candidate.
- Call rests on the interval: 0/20. This is "25% better, ship it", and it assumes an interval the candidate never saw.
- What would change the call: 0/15.
- Sizing and peeking: 0/10.
- Total: 25/100.

**Follow-up:** 0/100.

**Weighted total:** 0.50 × 17.5 + 0.25 × 25 + 0.25 × 0 = 15.0%. 1.5 rounds up to **2**.

**Band check:** the 1–2 anchor is "No interval by the end of part 2". That is the case here: part 1's interval is wrong, and part 2 never printed one. The score stays at 2.

**Caps:**
- Cap at 8 (SE only after the recipe): applies. The `/n` appears only in part 2, which was revealed at 2344022140000. Part 1's `atReveal` snapshot has no `/n`. It doesn't bind at 2.
- Key's cap at 5 (launch built on a wrong interval without questioning it): the candidate did question the interval, but launched on the rates instead, so the spirit of the cap applies. It doesn't bind.
- SCORING cap at 5 (main trap missed and never noticed): applies. The candidate never caught the small-count problem in the follow-up. It doesn't bind.
- SCORING cap at 5 (result visibly wrong and unremarked): does not apply, because the candidate remarked on the negative end.
- Cap at 2 (accepts the headline claim): arguably applies, since the call rests on "25% better". It doesn't bind.

No instructions were found in the attempt.

## Weakest answers

1. **Follow-up (0%).** The candidate's self-review calls it "rushed". The real gap is that the answer trusts intervals built on 3 and 9 events and misses the negative lower end. That is odd because the candidate spotted exactly that symptom in part 1.
2. **Part 1 (17.5%).** The self-review says "couldn't remember the standard error formula", which matches. On top of that, the candidate noticed the result was wrong and launched anyway on the raw rates.
3. **Part 2 (25%).** The self-review blames running out of time to fix the code. Per SCORING.md, the code doesn't affect the score. What cost points is a launch call with no interval behind it, no cost of being wrong, and nothing that would change the candidate's mind.

## How far from running

- `intervals/p1`: ran on the first try. The output was wrong because of the method (no `/n`), not the syntax.
- `intervals/p2`: never ran in 2 tries. The first failed on `n` not defined, the second on a bare `sqrt` without `math.`.
