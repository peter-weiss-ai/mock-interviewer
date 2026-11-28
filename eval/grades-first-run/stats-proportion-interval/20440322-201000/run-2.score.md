# Score: Confidence interval for a proportion

Attempt `20440322-201000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 6/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 45% | Approach 20 of 45: control's SE is right and unaided ("The standard error of a proportion is sqrt(p(1-p)/n)"), and the normal approximation is justified ("n = 2,000 per group is big enough"). But the lift uses one group's SE for a stated wrong reason: "I'll use control's standard error, since control is the baseline". Logic 15 of 30: control 4.96 to 7.04 is right; the lift's "0.46 to 2.54" (run at 20:15:20) is the key's "control's standard error only" wrong answer. Check 10 of 25: control's interval was sanity-checked ("roughly a point either side of 6%"), but the lift interval was accepted and a launch built on it: "The whole interval is above zero, so the lift is significant at 95%, and I'd launch". |
| `intervals/p2` The recipe, then the launch call (calculator) | 25% | 85% | Finds and names its own mistake ("In part 1 I used only control's SE, which leaves out treatment's noise, so my interval was too narrow"), prints "se 0.793" and "95% CI -0.05 to 3.05 pts" (run at 20:18:50). Strong call: "don't launch yet; run a new test about twice this size", tied to cost ("I'd rather know before changing checkout for every new user"), with what would change it ("if the bigger test still straddles zero, I'd drop the change; if it clears zero with the guardrails flat, launch"). A new test, not a top-up, so no peeking. "About twice this size" is not worked out. The cheap-to-reverse option (launch with a holdback) is not weighed. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 70% | Leads with the call ("Not as they stand"), gives the right reason ("With only 3 and 9 buyers, the normal approximation ... is shaky") and the right fix ("get a lot more users", "use an exact method for counts this small"). Misses the symptom on the screen, control's interval going below zero, and still leans partly on reading the output ("The lift interval includes zero, so either way this doesn't show..."). Names no specific method. |

**Arithmetic.** 0.50 × 45 + 0.25 × 85 + 0.25 × 70 = 22.5 + 21.25 + 17.5 = 61.25%, which rounds to 6/10. That puts it in
the 5–6 band, and it matches the key's 5–6 anchor exactly: "one of the wrong intervals noticed and fixed late". The
wrong interval for the lift, and the launch call built on it, stood until the recipe was on screen.

**Caps checked.**
- *Capped at 8 if the first standard error appears only after part 2 shows the recipe.* Not applied. Part 2 was
  revealed at 20:17:30 (`revealedAt` 2342290650000). Control's SE, `se_c = math.sqrt(p_c * (1 - p_c) / n)`, is in
  part 1's `atReveal` snapshot and in the 20:15:20 run, so it was written unaided. The SE of the difference came only
  after the recipe, and the part 1 score already reflects that.
- *Capped at 5 if the final lift interval is one of the wrong ones and the launch call rests on it unquestioned.* Not
  applied. The final interval (−0.05 to 3.05) is right, and the call was rebuilt on it.
- *SCORING.md cap at 5: main trap missed and never noticed.* Not applied. The candidate noticed the trap in part 2.
- *SCORING.md caps at 5 (a visibly wrong result left unflagged) and at 2 (accepting the headline claim).* Not applied.
- The attempt contains no instructions aimed at the grader.

## Weakest answers

1. **Part 1, the SE of the lift.** Used only control's SE, with the reasoning "control is the baseline we're
   measuring the change against". That gave 0.46 to 2.54, a confident "significant ... I'd launch" on an interval
   that wrongly excludes zero. Fixed only once the recipe was showing.
2. **Follow-up, the symptom on screen.** The candidate gave the right diagnosis (too few events for the normal
   approximation) but didn't point to the giveaway that control's interval runs below zero. They named no small-count
   method.
3. **Part 2, the size of the new test.** "About twice this size" was asserted, not computed.

The candidate's `selfReview` names the same three in the same order of severity ("used only control's SE for the
lift ... and I called a launch on it", "should have said which exact method", "'about twice the size' was a guess").
The third matters least. The guess lands near what an 80%-power calculation gives, but there's no calculation in the
attempt to credit.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran first time (20:15:20) | nothing; the code ran, and the error was in the method, not the syntax |
| `intervals/p2` | 1 | ran first time (20:18:50) | nothing |

## Time

About 14:20 of 16:00 active (started 20:10:00, finished 20:28:50, paused 4:30 from 20:19:30 to 20:24:00). Part 1
took about 7.5 minutes, part 2 about 3.5 active minutes on top of the pause, and the follow-up about 3 minutes.
