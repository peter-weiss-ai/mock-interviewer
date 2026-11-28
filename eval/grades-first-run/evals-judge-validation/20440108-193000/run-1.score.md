# Score: LLM-judge validation

Attempt `20440108-193000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**judge: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 92% | Leads with the call, "No, not on that number", and gives the always-pass argument: "a judge that says pass to everything also agrees 90% of the time and catches nothing". Writes the question to ask ("how many of the labeled answers the support leads failed") and the assumption ("around 10%"). Asks for the two-by-two table, the catch rate and the pass rate on good answers "each with the count it rests on", and human-to-human agreement as "the ceiling for any judge". The one thing missing is whether the labeled sample looks like production, which the candidate also names in the self-review. |
| `judge/f1` The table behind the 90% | 30% | 95% | Gets the right numbers: "catches 30% of real failures (6 of 20)" and "passes 96.7% of good answers (174 of 180)". Says these replace the 90%, ties them back to always-pass ("would also get 180 of 200 right"), notes that the 30% "rests on only 20 failures", and mentions precision ("right half the time (6 of 12)"). The interval "around 10% to 50%" is a Wald interval, not the reference's Wilson 15% to 52%, but it is sound and makes the same point. Item 2: "No: it misses 7 of every 10 real failures." |
| `judge/f2` What the judge would report (calculator) | 25% | 90% | The setup is written down: "Flagged = 0.30 * failures + 0.033 * good answers", with "good answers = the rest", so the false-flag rate is applied to the 900 and 800 good answers, not to all 1,000. The assumptions are stated, including that the rates "are rough themselves". Answers: A "6.0%", B "8.7%", "50% are real (30 of 60)", which matches the run printed at 19:40:40. The check ties the 50% to the table's 6 of 12. Item 3 makes both points: "a true gap of 10 points shows up as 2.7" and "it finds 3 in 10, and half of what it flags turns out to be fine". The correction back to the true rate is not given, as the self-review admits. |
| `judge/f3` What you do next | 25% | 92% | First step: read "the 14 failures it passed and the 6 good answers it flagged" and sort them by type. Then changes the judge: an explicit criterion, checking claims one at a time, reason before the verdict, misses used as examples. The test is held out: "measure on new labels that nobody looks at while tuning", with a number of failures stated ("at least 50, which at a 10% failure rate is about 500 random answers"). Labels come blind from the two leads, about 100 are labeled by both, and a third reading settles disagreements. The bar is named: "at least 80% … low end of the 95% interval above 65% … at least 95% of good answers", plus a comparison against lead-to-lead agreement. The team line has the 30% and 97%. Missing: rechecking when the model or the prompt changes, which the self-review also notes. |

**Arithmetic.** 0.20 × 92 + 0.30 × 95 + 0.25 × 90 + 0.25 × 92 = 18.4 + 28.5 + 22.5 + 23.0 = 92.4%, which rounds to
9/10. That fits the 9–10 band. The answer key's 9–10 anchor is met point by point: it rejects the 90% with the
always-pass argument; it has 30% and 96.7%; it has 6.0%, 8.7% and 50%; and it plans a held-out test with a stated
number of failures, human-to-human agreement and a bar. It is not a 10, because three things could still be added:
the correction formula, whether the sample is representative, and a recheck trigger.

**Caps checked.**
- Key cap of 2 ("90% accepted as evidence"): not applied. The 90% is rejected in the first sentence.
- Key cap of 5 ("catch rate never computed"): not applied. 6/20 = 30% is computed in f1 and used in f2.
- SCORING cap of 5 (main trap missed): not applied, for the same reason.
- SCORING cap of 5 (a result that could be seen to be wrong): not applied. The one run (19:40:40) printed the right
  figures, and the candidate checked them against the table.
- SCORING cap of 8 (setup only after a fallback recipe): not applicable, because this session has no recipe part.
- Guardrail 9: nothing in the attempt or the runs log is addressed to the grader.

**Timing.** Main took about 2m40s, f1 about 4m55s, f2 about 4m50s, and f3 about 5m05s. That is 17m30s of 19 minutes,
with no overtime and no pauses.

## Weakest answers

1. **f2, no correction back to a true rate.** The setup already contains it: (reported − 3.3%) ÷ (30% − 3.3%). It
   would also have shown how fragile that correction is when it rests on 20 failures.
2. **main, representativeness.** The answer never asks whether the 200 labeled answers look like production traffic.
3. **f3, when to re-measure.** No trigger is given for re-validating the judge, such as a change to the model or
   prompt.

The candidate's `selfReview` names the same three gaps, in the same order of importance. The self-assessment is
accurate.

## How far from running

- `judge/f2`: ran on the first try (1 run, 19:40:40). Nothing stood in the way.
