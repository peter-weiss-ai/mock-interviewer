# Score: LLM-judge validation

Attempt `20440115-201500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 92% | Opens with "No, not yet" and gives the always-pass argument: "a judge that just says pass every time also gets 90% agreement and catches zero failures". It writes the question and an assumption ("what share of the labeled answers the humans failed; I'll assume around 10%"), and asks for the confusion matrix, "recall on failures" and "the pass rate on good answers". It also asks how often "the two support leads agree with each other" and whether the sample is "a random draw from real traffic". The one gap: it never asks how many human failures those rates would rest on. |
| `judge/f1` The table behind the 90% | 30% | 85% | Gives the right numbers: "flags 6 of the 20 ... recall on failures is 30%; it misses 14", "passes 174 of 180, 96.7%", and names those two as the replacement for 90%. Precision is mentioned too ("only 6 of its 12 fails are real failures, so a flag from it is a coin flip"). Item 2 is a clear no with a reason ("misses 70% of failures"). It never says that the 30% rests on only 20 failures or how wide that makes it. |
| `judge/f2` What the judge would report (calculator) | 25% | 92% | The setup is right and written down: "Catch rate 6/20 = 0.30 applied to the real failures, false-flag rate 6/180 = 0.033 applied to the good answers". The answers are "A: ... 6.0% (true 10%), and 50% of the flags are real. B: ... 8.7% (true 20%)", printed in the run at 20:28:10. The sanity check ties A's 50% back to the table's 6 of 12. The reading is right: "the gap shrinks from 10 points to 2.7 ... directionally OK for comparing releases with the same judge ... For finding failures it's weak: it misses 70% and half of what it hands you is fine." There is no correction back to the true rate, which the key credits but doesn't require. |
| `judge/f3` What you do next | 25% | 55% | Item 1 is strong: read "the 14 failures the judge passed", then go "claim by claim", quote the supporting sentence, and give "a short reason before the verdict". Item 2 is the weak spot the key names: "Re-run the new prompt on the same 200 labeled answers ... there's no new labeling". That tunes and tests on the same labels, with no held-out set and no count of failures needed. The plan to have "both leads re-label 50 of them independently" to measure human agreement is credited. Item 3 names a bar ("recall on failures of at least 80% and at least 95% of good answers passed"), but not on held-out data and with no interval floor. The line for the team is good ("only catches 30% of real failures (6 of 20)"), though it leaves out the pass rate. |

**Arithmetic.** 0.20 × 92 + 0.30 × 85 + 0.25 × 92 + 0.25 × 55 = 18.4 + 25.5 + 23.0 + 13.75 = 80.65%, which rounds to
8/10. That is in the 7–8 band, which matches the key's anchor: the two rates and the reported rates are right, with one
real gap. The gap is the validation plan, which has no held-out set and no count of failures. The 9–10 anchor needs
"a held-out test with a stated number of failures", and this attempt doesn't have one, so the score isn't moved.

**Caps checked.**
- Cap of 2 (90% accepted as evidence): not applied. The 90% is rejected in the first sentence.
- Cap of 5 (catch rate never computed): not applied. 6/20 = 30% is computed in f1 and used in f2.
- Cap of 8 (setup only after a fallback recipe): not applied. There is no recipe part.
- Cap of 5 (a result the candidate could have seen was wrong): not applied. Every number is right.
- Nothing in the attempt or the runs log reads as an instruction to the grader.

## Weakest answers

1. **Follow-up 3, item 2: testing on the tuning set.** Re-scoring the same 200 labels after changing the prompt to fix
   the 14 misses rewards overfitting to those 14. A held-out set needs enough failures (about 50 to 100) to pin
   down the catch rate.
2. **Follow-up 1: the 20 failures.** The 30% is reported without saying that it rests on 20 cases.
3. **Follow-up 3, item 3: the bar.** It is named, but not tied to held-out data or an interval floor.

The candidate's own note puts follow-up 2 first ("not sure the false flags should come out of the 900 good answers
rather than all 1,000"). That worry is unfounded: applying the false-flag rate to the 900 good answers is right, and it
gives the 6.0% they wrote. The B real share they say they left out was not asked for. On "the main answer took a while
to get to the point": the answer leads with "No, not yet", so this is a small issue at most. "Not sure 80% recall is
the right bar" is close to the real gap, which is less about the number than about where it is measured.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 3 | ran, printed `A 60.0 6.0% real 50%` / `B 86.7 8.7% real 69%` | the first run (20:26:40) was missing a closing parenthesis on `print(`, which raised a SyntaxError; it ran at 20:27:25 |

## Time

18:50 of 19:00, with no pause and no overtime. Main took about 3.5 minutes, follow-up 1 about 5, follow-up 2 about 6
and follow-up 3 about 4.5.
