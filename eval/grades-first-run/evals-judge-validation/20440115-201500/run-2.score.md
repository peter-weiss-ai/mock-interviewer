# Score: LLM-judge validation

Attempt `20440115-201500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | Leads with the call, "No, not yet", and gives the always-pass argument: "a judge that just says pass every time also gets 90% agreement and catches zero failures." Writes the question and the assumption ("what share of the labeled answers the humans failed; I'll assume around 10%"). Asks for the confusion matrix, "recall on failures" and "the pass rate on good answers", how often "the two support leads agree with each other", and whether the sample is "a random draw from real traffic or hand-picked". The one gap: it never asks how many human failures the rates would rest on. |
| `judge/f1` The table behind the 90% | 30% | 85% | The right numbers, with the right denominators: "flags 6 of the 20 ... recall on failures is 30%; it misses 14", "passes 174 of 180, 96.7%", and says those two go in place of 90%. Also names precision: "only 6 of its 12 fails are real failures, so a flag from it is a coin flip." Item 2 is one sentence: "No: a judge that misses 70% of failures can't replace the humans." The gap: it never says the 30% rests on only 20 failures, so it is uncertain (the key's interval runs from about 15% to 52%). |
| `judge/f2` What the judge would report (calculator) | 25% | 92% | Approach 42 of 45: "Catch rate 6/20 = 0.30 applied to the real failures, false-flag rate 6/180 = 0.033 applied to the good answers", with the assumption "Same two rates on both releases as in the table". Logic 30 of 30: false flags are taken from the 900 and 800 good answers, not from all 1,000. The 20:28:10 run printed "A 60.0 6.0% real 50%" and "B 86.7 8.7% real 69%", and the Check box gives A 6.0%, B 8.7% and 50%. Check 20 of 25: run and read, with a sanity check ("A's 50% matches the 6 of 12 in the table"). Item 3 is good: "the gap shrinks from 10 points to 2.7 ... directionally OK for comparing releases with the same judge ... For finding failures it's weak: it misses 70% and half of what it hands you is fine." It doesn't give the correction back to the true rate (optional credit), and it says nothing about the gap's noise. |
| `judge/f3` What you do next | 25% | 55% | Item 1 is good: read "the 14 failures the judge passed", guess at the pattern ("mostly supported with one claim that isn't"), then go claim by claim, quote the support, and ask for "a short reason before the verdict". It doesn't mention the 6 false flags. Item 2 makes the mistake the key calls weak: "Re-run the new prompt on the same 200 labeled answers ... there's no new labeling". That tunes and tests on the same labels, with no held-out set and no count of failures for the test. It does gain credit for "have both leads re-label 50 of them independently to see how much they agree". Item 3 is solid: a named bar, "recall on failures of at least 80% and at least 95% of good answers passed", with no interval or floor, and a good line for the team: "The judge only catches 30% of real failures (6 of 20), so it can't replace hand-labeling yet". |

**Arithmetic.** 0.20 × 90 + 0.30 × 85 + 0.25 × 92 + 0.25 × 55 = 18 + 25.5 + 23 + 13.75 = 80.25%, which rounds to
8/10. That is in the 7–8 band (the right approach and a clear answer, with one real gap). The key's 7–8 anchor fits:
both rates and the reported rates are right, and the gap is the validation plan, which has no held-out set and no
count of failures. The 9–10 anchor needs "a held-out test with a stated number of failures", which is missing, so
the score stays at 8.

**Caps checked.**
- *Cap of 2 (the 90% accepted as evidence):* not applied. Part 1 rejects it with the always-pass argument.
- *Cap of 5 (the catch rate never computed):* not applied. 6/20 = 30% is computed in f1 and used in f2.
- *Cap of 5 (the main trap missed):* not applied, for the same reasons.
- *Cap of 5 (a result that was plainly wrong):* not applied. 6.0%, 8.7%, 50% and 69% are all plausible and right.
- *Cap of 8 (setup only after a fallback):* not applicable. The session has no recipe part.

Nothing in the attempt or the runs log gave instructions to the grader.

**Reference answers.** Running the key's blocks was not possible in this grading run, because shell access was
denied. The numbers used here are the key's `result` blocks, which `tests/test_reference_answers.py` checks. The
candidate's f2 numbers come from their own printed run at 20:28:10, and they match the key.

## Weakest answers

1. **f3 item 2: validating on the same 200 labels used to tune.** A prompt fixed by reading the 14 misses will score
   better on those same 14, whether or not it generalizes. The plan needs a held-out or fresh labeled set with enough
   failures (about 50 or more), and the catch rate reported with an interval.
2. **f1: the 30% rests on 20 failures.** The candidate didn't mention the uncertainty, and that same gap shows up
   again in f3.
3. **Part 1: no question about how many failures were labeled.**

The candidate's `selfReview` names different things: (1) "I didn't write down the real share for release B, and
I'm not sure the false flags should come out of the 900 good answers rather than all 1,000"; (2) "The main answer
took a while to get to the point"; (3) "Not sure 80% recall is the right bar." On (1), the question only asks for
release A's share. The 69% was printed, and using the 900 good answers is correct, so this is not a weakness. On (2),
the main answer leads with "No, not yet", so it gets to the point fast enough. On (3), 80% is a reasonable named bar.
The real gap there is that it has no interval or floor. The self-review misses the biggest problem, which is testing
on the tuning set.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 3 | ran, printed A and B lines | the first run (20:26:40) was missing the closing parenthesis on `print(` and gave a SyntaxError; fixed at 20:27:25, and the output was formatted at 20:28:10 |

Close to running: one missing parenthesis, fixed within a minute.

## Time

18:50 of 19:00, no pauses and no overtime. Part 1 took about 3.5 minutes, follow-up 1 about 5, follow-up 2 about 6,
and follow-up 3 about 4.5.
