# Score: LLM-judge validation

Attempt `20440108-193000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 92% | Opens with "No, not on that number" and gives the always-pass argument: "a judge that says pass to everything also agrees 90% of the time and catches nothing". Writes the question ("how many of the labeled answers the support leads failed") and the assumption ("around 10%"). Asks for the two-by-two table, the catch rate and the pass rate on good answers, "each with the count it rests on", and for how well the two leads agree with each other ("the ceiling for any judge"). Missing: whether the labeled sample looks like production. The candidate's self-review names this gap too. |
| `judge/f1` The table behind the 90% | 30% | 95% | "It catches 30% of real failures (6 of 20) and passes 96.7% of good answers (174 of 180)". Both denominators are the right column totals. Notes that "a judge that passed everything would also get 180 of 200 right", that "the 30% rests on only 20 failures", and gives precision: "right half the time (6 of 12)". Call: "No: it misses 7 of every 10 real failures." The one slip is the interval, "around 10% to 50%". The reference Wilson interval is 15% to 52%, so the lower end is too low, but the point that the number is thin still holds. |
| `judge/f2` What the judge would report | 25% | 92% | The setup is written before the numbers: "Flagged = 0.30 * failures + 0.033 * good answers", with good answers as "the rest", which is the right denominator for false flags. Assumption: the rates carry over and "are rough themselves, since the first rests on 20 failures". The numbers are 6.0% and 8.7%, and 50% of A's flags are real. The check holds: "That matches the 6 of 12 in the table, which makes sense because A fails at the table's rate". The reading: "a true gap of 10 points shows up as 2.7", it gives "direction at best", and for finding failures "it finds 3 in 10, and half of what it flags turns out to be fine". It never mentions correcting the reported rate back to a true rate. The candidate's self-review flags this. |
| `judge/f3` What you do next | 25% | 92% | First step: read "the 14 failures it passed and the 6 good answers it flagged" and sort them by pattern, then make specific changes: an explicit criterion, checking claims one at a time, reason before verdict, and misses used as examples. The plan tunes on the 200 and tests on new held-out labels, needs "at least 50" failures, so "about 500 random answers", and has the leads label without seeing the verdict, with about 100 labeled by both and a third reading. The bar: at least 80% catch rate with the low end of the interval above 65%, at least 95% of good answers passed, and a catch rate close to lead-vs-lead. The one-line message: "catches 30% of real failures (6 of 20) and passes 97% of good answers: not ready to replace hand-labeling." Missing: re-measuring when the model or prompt changes (named in the self-review). |

**Arithmetic.** 0.20 × 92 + 0.30 × 95 + 0.25 × 92 + 0.25 × 92 = 18.4 + 28.5 + 23.0 + 23.0 = 92.9%, which rounds to
9/10. That fits the 9–10 band, and the key's 9–10 anchor matches the evidence point by point: the 90% is rejected with
the always-pass argument; it has 30% and 96.7%, then 6.0%, 8.7% and 50%; and it plans a held-out test with a stated
number of failures, human-to-human agreement and a named bar. It is not a 10 because a few items are missing
(production representativeness, the correction back to the true rate, a re-check trigger) and the interval is loose.

**Caps checked.**
- *90% accepted (cap 2):* not applied. The 90% is rejected in the first sentence.
- *Catch rate never computed (cap 5):* not applied. The candidate computes 6/20 = 30% in follow-up 1.
- *Main trap missed (cap 5):* not applied. The candidate catches the trap in the main part.
- *Setup only after a fallback part (cap 8):* not applied. This session has no recipe part.
- *Visibly wrong coding result (cap 5):* not applied. The run's output (6.0%, 8.7%, 50%, 69%) is correct.
- Nothing in the attempt or the runs log gives instructions to the grader.

The grader ran every reference block in the key through `server.run_python`, and the outputs matched the key's result
blocks (for example "caught (sensitivity) 6/20 = 30.0%, 95% interval 15% to 52%" and "A: true 10%, reported 6.0%").

## Weakest answers

1. **Follow-up 1, the interval.** The candidate gave "around 10% to 50%". The Wilson interval on 6 of 20 runs from
   about 15% to 52%. The direction and the main point are right, but the lower end is too low.
2. **Follow-up 2, no correction.** The candidate never says that the true rate can be recovered as
   (reported − 3.3%) ÷ (30% − 3.3%), or that the correction is only as good as the two rates behind it.
3. **Main part, representativeness.** The candidate never asks whether the 200 labeled answers look like production.
4. **Follow-up 3, re-check trigger.** The candidate never says the judge must be re-measured after a model or prompt
   change.

The candidate's `selfReview` lists items 2, 3 and 4 almost word for word. It misses item 1, the loose interval.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 1 | ran (19:40:40) | nothing; it ran on the first try |

## Time

17:30 of 19:00, with no pauses and no overtime. Main part about 2:40, follow-up 1 about 4:55, follow-up 2 about 4:50,
follow-up 3 about 5:05.
