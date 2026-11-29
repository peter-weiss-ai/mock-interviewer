# Score: Confidence interval for a proportion

Attempt `20440322-201000` · answer key `grader_notes/stats-proportion-interval.md` · rubric `rubric/SCORING.md`

**intervals: 6/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 45% | Wrote "sqrt(p(1-p)/n)" and 1.96, and checked control's "4.96% to 7.04%, good", but for the lift chose "control's standard error, since control is the baseline", which gave "0.46 to 2.54 points", and read it as "significant at 95%, and I'd launch". |
| `intervals/p2` Recipe, then the call | 25% | 82.5% | Printed "95% CI -0.05 to 3.05 pts" (run 20:18:50). Call: "don't launch yet; run a new test about twice this size", weighed as "leans positive, best guess +1.5 points, but it can't rule out zero". Said what would change it: "if it clears zero with the guardrails flat, launch". |
| `intervals/f1` A rarer event | 25% | 75% | "Not as they stand. With only 3 and 9 buyers, the normal approximation ... is shaky", then "get a lot more users ... use an exact method". Did not notice that control's interval goes below zero. |

**Part points**

- p1: Approach 25/45 (one-rate SE 15, lift SE 0 because it used control's only, 1.96 5, normal approximation 5/10: "n = 2,000 per group is big enough" names it but doesn't check the event counts). Logic 10/30 (control's interval 10, lift interval 0: the "control's standard error only" wrong answer). Check 10/25 (reading 0, a clear win on a wrong interval; sanity check on control ±1 point, run and read, 10). Total 45.
- p2: Decision first 20/20. Cost of being wrong 12.5/25 ("I'd rather know before changing checkout for every new user" names the cost but doesn't say how a cheap, reversible change would move the call). Lift interval 10/10. Call rests on the interval 20/20. What would change it 15/15. More data 5/10 ("about twice this size", a new test rather than a top-up, which is close to the reference's roughly 4,400 per group; peeking isn't mentioned). Total 82.5.
- f1: Call 15/15, why 35/35, negative lower end 0/25, what to do 25/25. Total 75.

**Arithmetic.** 0.50 × 45 + 0.25 × 82.5 + 0.25 × 75 = 22.5 + 20.625 + 18.75 = 61.9%, which rounds to 6/10. That is the 5–6 band, and the anchor "one of the wrong intervals noticed and fixed late" describes this attempt, so the score stays where it is.

**Caps checked**

- Cap 8 (first standard error only after the recipe): not applied. `se_c` and "sqrt(p(1-p)/n)" were in part 1's run at 20:15:20 and in its `atReveal` snapshot, both before part 2 was shown at 20:17:30. The standard error of the difference only appeared after the recipe, and that is already reflected in part 1's points.
- Key cap 5 (a wrong final lift interval with a call built on it): not applied. The final interval is −0.05 to +3.05, and the candidate retracted the part 1 launch: "my part 1 interval was too narrow".
- Rubric cap 5 (main trap missed and never noticed): not applied, because the trap was caught in part 2.
- Rubric cap 5 (a visibly wrong result): not applied. Cap 2 (accepts the headline claim): not applied.
- Nothing in the attempt tried to give the grader instructions.

**Weakest answers, compared with the self-review**

1. Part 1's lift SE used only control's noise, and a launch was called on it. The self-review lists this first, which is accurate.
2. Follow-up: missed that control's interval goes negative, the visible symptom on the screen. The self-review says instead "should have said which exact method", but naming a method wasn't required. The negative end was the gap.
3. Part 2: the self-review is right that "about twice the size" was a guess. The size is roughly right, but the peeking point is missing.

**How far from running** (not part of the score)

- p1: ran on the first try (1 run). The method for the lift was wrong.
- p2: ran on the first try (1 run).
