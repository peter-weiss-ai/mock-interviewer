# Score: Confidence interval for a proportion

Attempt `20440322-201000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 6/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 45% | Approach 20 of 45: control's setup is right and unaided ("The standard error of a proportion is sqrt(p(1-p)/n), so control's interval is 6% +/- 1.96 x SE"), and the normal approximation is named ("n = 2,000 per group is big enough"). But the lift's standard error is wrong by design: "I'll use control's standard error, since control is the baseline". Logic 15 of 30: control 4.96 to 7.04 is right; the lift interval printed at 20:15:20, "0.46 to 2.54", is the key's "control's standard error only" wrong answer. Check 10 of 25: control's interval checked against "roughly a point either side of 6%"; the lift interval was not questioned, and the part ends "the lift is significant at 95%, and I'd launch". |
| `intervals/p2` Recipe, then the launch call (calculator) | 25% | 85% | Names its own error: "In part 1 I used only control's SE, which leaves out treatment's noise, so my interval was too narrow." Run at 20:18:50 printed "se 0.793" and "95% CI -0.05 to 3.05 pts". The call leads with a decision and a reason: "don't launch yet; run a new test about twice this size ... it can't rule out zero", with what would change it ("if the bigger test still straddles zero, I'd drop the change; if it clears zero with the guardrails flat, launch"). A new test rather than topping up avoids peeking. Thin on the cost-of-being-wrong trade-off (cheap and reversible vs. not), and "about twice this size" is unworked (the candidate's own self-review calls it "a guess"). |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 70% | Right call and right reason: "Not as they stand. With only 3 and 9 buyers, the normal approximation behind the plus-or-minus 1.96 formula is shaky", with a fix ("get a lot more users ... use an exact method for counts this small"). Misses the symptom on screen, control's interval going below zero (−0.10%), and leans partly on "The lift interval includes zero, so either way this doesn't show that gift card buying went up", which reads the untrusted output. No method named (not required). |

**Arithmetic.** 0.50 × 45 + 0.25 × 85 + 0.25 × 70 = 22.5 + 21.25 + 17.5 = 61.25%, which rounds to 6/10. That sits in
the 5–6 band and matches the key's anchor for it: "one of the wrong intervals noticed and fixed late". No band move.

**Caps checked.**
- Key, capped at 8 if the first standard error appears only after part 2's recipe: not applied. Control's standard
  error is in part 1's code and Think-out-loud boxes, run at 20:15:20, before part 2 was revealed at 20:17:30
  (`revealedAt` 2342290650000; part 1's `atReveal` snapshot holds it). The lift's correct setup did come only after
  the recipe; that is already priced into part 1's 45%, and a cap of 8 would not bind at 6 anyway.
- Key, capped at 5 if the final lift interval is a wrong one and the call is built on it: not applied. The final
  interval is the right one (−0.05 to +3.05), and the launch call was withdrawn and rebuilt on it.
- Rubric, capped at 5 for a main trap never noticed: not applied; noticed and fixed in part 2.
- Rubric, capped at 5 for a visibly wrong result left unremarked, and capped at 2 for accepting the headline: not
  applied.

Nothing in the attempt or runs log contained instructions to the grader.

## Weakest answers

1. **Part 1, the lift's standard error.** Control's standard error alone gave 0.46 to 2.54, an interval that excludes
   zero, and a confident launch on it. Only the recipe brought out the sum of squares.
2. **Follow-up, the negative lower bound.** The strongest evidence that the formula failed, control's interval
   starting at −0.10%, went unmentioned.
3. **Part 2, the size of the next test.** "About twice this size" was not worked out.

The candidate's self-review names the same three things ("used only control's SE for the lift ... Caught it in part
2", "should have said which exact method", "'about twice the size' was a guess"). On the follow-up, naming a method
matters less than the missed negative bound.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran, 20:15:20 | nothing: ran first time (the number was wrong, not the code) |
| `intervals/p2` | 1 | ran, 20:18:50 | nothing: ran first time |

## Time

14:18 of 16:00 active (858 s on the question, plus a 4:30 pause). Part 1 took about 7.5 minutes, part 2 about 3.5
(excluding the pause), and the follow-up about 3.
