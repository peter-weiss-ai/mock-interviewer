# Score: LLM-judge validation

Attempt `20440115-201500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10** (`judge`)

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | Leads with the call ("No, not yet"), gives the always-pass argument ("a judge that just says pass every time also gets 90% agreement and catches zero failures"), writes the question and the assumption ("what share of the labeled answers the humans failed; I'll assume around 10%"), and asks for the confusion matrix, "recall on failures" and "the pass rate on good answers", plus the two leads' agreement with each other and whether the sample is "a random draw from real traffic". Missing: how many human failures the rates would rest on. |
| `judge/f1` The table behind the 90% | 30% | 85% | The right two numbers, with the right denominators: "flags 6 of the 20 ... recall on failures is 30%" and "passes 174 of 180, 96.7%", reported "in place of 90%"; precision noted ("only 6 of its 12 fails are real failures, so a flag from it is a coin flip"). Item 2 is a clear no in one sentence ("misses 70% of failures"). Missing: that the 30% rests on only 20 failures and is very uncertain. |
| `judge/f2` What the judge would report (calculator) | 25% | 92% | Setup written in the Think out loud boxes: "Catch rate 6/20 = 0.30 applied to the real failures, false-flag rate 6/180 = 0.033 applied to the good answers. Reported = (caught + false flags) / 1000. Share real = caught / flagged", with the assumption "Same two rates on both releases". Answers: "A: 30 + 30 = 60 flagged, 6.0% ... 50% of the flags are real. B: 60 + 26.7 = 86.7 flagged, 8.7%", read from the 20:28:10 run. A real check: "A's 50% matches the 6 of 12 in the table". Interpretation lands: "the gap shrinks from 10 points to 2.7 ... directionally OK for comparing releases with the same judge ... it misses 70% and half of what it hands you is fine." Not credited extra, as optional: the correction back to the true rate. |
| `judge/f3` What you do next | 25% | 50% | Item 1 strong: read "the 14 failures the judge passed", then claim-by-claim checking, quoting the supporting sentence, reason before verdict. Item 2 is the key's weak answer: "Re-run the new prompt on the same 200 labeled answers ... no new labeling" tunes and tests on the same labels, with no held-out set and no number of failures needed; credit for having "both leads re-label 50 of them independently" to measure human agreement. Item 3: a named bar ("recall on failures of at least 80% and at least 95% of good answers passed") with no interval or sample-size condition, and a good line to send ("only catches 30% of real failures (6 of 20) ... will report recall, not agreement"). |

**Arithmetic.** 0.20 × 90 + 0.30 × 85 + 0.25 × 92 + 0.25 × 50 = 18 + 25.5 + 23 + 12.5 = 79.0%, which rounds to
8/10. That sits in the 7–8 band and fits the key's anchor ("the two rates and the reported rates right, with one gap
... no count of failures"): the gap here is the validation plan, which reuses the 200 tuning labels and never sizes
the failures it needs. Not moved.

**Caps checked.**
- Cap 2 (90% accepted as evidence): not applied; the first sentence rejects it with the always-pass argument.
- Cap 5 (catch rate never computed): not applied; 6/20 = 30% is computed in f1 and used in f2 and f3.
- Cap 8 (setup only after a fallback part): not applied; the session has no recipe part.
- Cap 5 (a result the candidate could have seen was wrong): not applied; every number is right and checked against the table.

Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Follow-up 3, item 2: tuning and testing on the same 200 labels.** The candidate calls this "an apples-to-apples
   comparison", but a prompt fixed by reading those 14 misses will look better on them whether or not it generalizes.
   No held-out set and no count of failures needed for the new catch rate.
2. **The thin denominator, never mentioned.** The 30% rests on 20 failures (f1, and again in the f3 plan).
3. **Follow-up 3, item 3: the bar has no uncertainty attached.** 80% and 95% are named, but not on what set or with
   what interval.

The candidate's own note names different things: "I didn't write down the real share for release B" (not asked; the
69% was printed at 20:28:10), "not sure the false flags should come out of the 900 good answers rather than all
1,000" (they were right: 900 is correct), "The main answer took a while to get to the point" (it opens with "No, not
yet"), and "Not sure 80% recall is the right bar" (the bar is reasonable; what it lacks is the held-out set and the
interval). The real weakness, the validation plan, is not in the note.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 3 | ran, `A 60.0 6.0% real 50%` / `B 86.7 8.7% real 69%` | the first run (20:26:40) had a missing closing parenthesis on `print(`; fixed at 20:27:25, then reformatted at 20:28:10 |

## Time

18:51 of 19:00. Main about 3.5 minutes, follow-up 1 about 5, follow-up 2 about 6, follow-up 3 about 4.
