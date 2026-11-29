# Score: LLM-judge validation

Attempt `20440115-201500` · answer key [`grader_notes/evals-judge-validation.md`](../../../../../grader_notes/evals-judge-validation.md) · rubric [`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**judge: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | The call comes first ("No, not yet") 15/15. The always-pass argument is there ("a judge that just says pass every time also gets 90% agreement and catches zero failures") 30/30. Asks the question and makes an assumption ("what share of the labeled answers the humans failed; I'll assume around 10%") 15/15. Asks for "the confusion matrix" plus recall on failures and the pass rate on good answers 20/20. Never asks how many human failures the rates would rest on, and never mentions sample size 0/10. Covers both human-to-human agreement and "a random draw from real traffic or hand-picked" 10/10. |
| `judge/f1` The table behind the 90% | 30% | 85% | "flags 6 of the 20 ... 30%; it misses 14" 35/35. "passes 174 of 180, 96.7%" 20/20. "The agreement is driven by the 174 passes" 10/10. Says nothing about 20 failures being a thin base, and gives no interval 0/15. "only 6 of its 12 fails are real failures, so a flag from it is a coin flip" 5/5. "No: a judge that misses 70% of failures can't replace the humans" 15/15. |
| `judge/f2` What the judge would report (calculator) | 25% | 85% | Approach 45/45: "Catch rate 6/20 ... applied to the real failures, false-flag rate 6/180 ... applied to the good answers", and "Share real = caught / flagged". Also: "the gap shrinks from 10 points to 2.7 ... directionally OK for comparing releases with the same judge" (it leaves out the noise, but the condition is there), and "misses 70% and half of what it hands you is fine". Logic 30/30: A at 6.0%, B at 8.7%, 50% of A's flags real. Check 10/25: counts for both releases ("A: 30 + 30 = 60 flagged ... B: 60 + 26.7 = 86.7") 10/10. No correction back to the true rate 0/15. |
| `judge/f3` What you do next | 25% | 35% | Reads "the 14 failures the judge passed" and names a pattern, but not the 6 false flags 5/10. The changes come from that pattern (claim by claim, quote the support, reason before the verdict) 10/10. Plans to "Re-run the new prompt on the same 200 labeled answers", which tunes and tests on the same labels 0/15. No number of failures for a test set 0/20. "have both leads re-label 50 of them independently" gives an overlap but no third reading 5/10. No intervals and no recheck plan 0/5. The bar, "recall on failures of at least 80% and at least 95% of good answers passed", has no interval and no held-out set 10/20. The line gives "catches 30% of real failures (6 of 20)" and the call, but leaves out the pass rate on good answers 5/10. |

**Arithmetic.** 0.20 × 90 + 0.30 × 85 + 0.25 × 85 + 0.25 × 35 = 18 + 25.5 + 21.25 + 8.75 = 73.5%, which rounds to
7/10. That lands in the 7–8 band, and the anchor fits: the two rates and the reported rates are right, and the one
real gap is the validation plan. The candidate would test on the 200 labels they tuned on, and never says how many
failures a test needs. No move to another band was needed.

**Caps checked.**
- Cap of 2 (90% accepted as evidence): not applied. The 90% is rejected in the first line, with the always-pass argument.
- Cap of 5 (catch rate never computed): not applied. 6/20 = 30% is computed in f1 and used in f2.
- Cap of 8 (setup only after a fallback part): not applied. This session has no fallback parts.
- Caps of 5 in SCORING.md (main trap missed, or an impossible result not noticed): not applied.
- Nothing in the attempt or the runs log tries to give instructions to the grader.

## Weakest answers

1. **f3, validating on the same labels.** "Re-run the new prompt on the same 200 labeled answers" means the prompt
   is tuned and then judged on one set. There is no held-out set and no count of failures, and the new catch rate
   would still rest on the same 20 failures.
2. **The 20 failures are never called thin.** This is missing from both main and f1. No interval is given for the 30%.
3. **f2, no correction back to the true rate.** The candidate never reverses the judge's reported rate to estimate
   the true failure rate.

How this compares with the candidate's `selfReview`:
- "not sure the false flags should come out of the 900 good answers rather than all 1,000": the 900 is right.
- "didn't write down the real share for release B": that is true of the Think out loud box, but the 20:28:10 run
  printed "real 69%".
- "Not sure 80% recall is the right bar": 80% is a reasonable bar. What it lacks is an interval and a held-out set.

The self-review misses the biggest gap, which is testing on the same 200 labels.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 3 | ran, printed `A 60.0 6.0% real 50%` / `B 86.7 8.7% real 69%` | The first run (20:26:40) hit a SyntaxError from a missing closing parenthesis on `print(`. It was fixed at 20:27:25. |

## Time

18:50 of 19:00 (1,130 s from start to finish, no pauses, no overtime).
