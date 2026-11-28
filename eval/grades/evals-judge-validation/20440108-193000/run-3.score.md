# Score: LLM-judge validation

Attempt `20440108-193000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | Leads with "No, not on that number", gives the always-pass argument ("a judge that says pass to everything also agrees 90% of the time and catches nothing"), writes the question ("how many of the labeled answers the support leads failed") and the assumption ("around 10%"). Asks for the two-by-two table, the catch rate and the pass rate "each with the count it rests on", and the leads' agreement with each other "because that's the ceiling for any judge". Missing: whether the 200 labeled answers look like production. |
| `judge/f1` The table behind the 90% | 30% | 95% | "It catches 30% of real failures (6 of 20) and passes 96.7% of good answers (174 of 180)", notes the always-pass judge "would also get 180 of 200 right", that "the 30% rests on only 20 failures ... plus or minus about 20 points at 95%, somewhere around 10% to 50%", and precision "6 of 12". Call: "No: it misses 7 of every 10 real failures." The interval is the normal-approximation one (10% to 50%); the key's Wilson interval runs 15% to 52%, a small difference that doesn't change the point. |
| `judge/f2` What the judge would report | 25% | 95% | Setup written before the numbers: "Flagged = 0.30 * failures + 0.033 * good answers. Reported failure rate = flagged / 1,000. Share of flags that are real = caught / flagged", with the false flags applied to the good answers only. Numbers: "6.0% against a true 10%", "8.7% against a true 20%", "50% are real (30 of 60)". Check: "That matches the 6 of 12 in the table, which makes sense because A fails at the table's rate." Reading: "a true gap of 10 points shows up as 2.7 ... it finds 3 in 10, and half of what it flags turns out to be fine." Not given: the correction back to a true rate (the candidate's own self-review names this). |
| `judge/f3` What you do next | 25% | 90% | First look: read "the 14 failures it passed and the 6 good answers it flagged" and sort them by pattern; changes: an explicit criterion, claim-by-claim checking, "reason before the verdict", misses as worked examples. Check: tune on the 200, measure on new held-out labels with "at least 50 [failures], which at a 10% failure rate is about 500 random answers", labeled blind by the two leads, "about 100 get labeled by both", "a third reading settles their disagreements". Bar: "at least 80% of real failures with the low end of the 95% interval above 65%", "at least 95% of good answers", and close to lead-vs-lead agreement. A one-line message to the team. Missing: when to measure the judge again (after a model or prompt change). |

**Arithmetic.** 0.20 × 90 + 0.30 × 95 + 0.25 × 95 + 0.25 × 90 = 18 + 28.5 + 23.75 + 22.5 = 92.75%, which rounds to
9/10. That is in the 9–10 band and matches the key's 9–10 anchor point by point (always-pass argument; 30% and 96.7%;
6.0%, 8.7% and 50%; a held-out test with a stated number of failures, human-to-human agreement and a bar). Not a 10:
three small items are left to add (production representativeness, the correction formula, a re-measure cadence).

**Caps checked.**
- Cap 8 (setup only after a fallback recipe): not applicable; the session has no recipe part.
- Cap 2 (the 90% accepted and built on): not applied; rejected in the first sentence of `judge/main`.
- Cap 5 (catch rate never computed): not applied; 6 of 20 = 30% in `judge/f1`.
- Cap 5 (main trap missed): not applied; the always-pass trap is named in `judge/main` and quantified in `judge/f1`.
- Cap 5 (a result that is visibly wrong): not applied; the one run's output (19:40:40) matches the reference.

No text in the attempt or runs log asked the grader to do anything.

**Time.** 1,050 seconds of the 19 minutes used (startedAt to finishedAt, no pauses, no overtime): about 160 s on the
main part, 295 s on follow-up 1, 290 s on follow-up 2 and 305 s on follow-up 3, from the reveal times.

## Weakest answers

1. **Follow-up 2, no correction.** The candidate had both rates and could have inverted them: true rate =
   (reported − 3.3%) ÷ (30% − 3.3%), with the caveat that it rests on 20 failures.
2. **Main part, representativeness.** Nothing on whether the 200 labeled answers look like production traffic.
3. **Follow-up 3, re-measurement.** No trigger for checking the judge again when the model or prompt changes.

The candidate's `selfReview` names exactly these three ("didn't say how you could correct the judge's reported rate",
"didn't ask whether the 200 labeled answers look like what the assistant gets in production", "didn't say when to
measure the judge again"). The self-assessment is accurate.

## How far from running

- `judge/f2`: ran on the first try (1 run, 19:40:40), printing "A reported 6.0% (30 real + 30.0 false) real share of
  flags 50%" and "B reported 8.7% (60 real + 26.7 false) real share of flags 69%". Nothing stood in the way.
