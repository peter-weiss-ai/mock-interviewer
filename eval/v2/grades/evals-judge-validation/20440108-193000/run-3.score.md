# Score: LLM-judge validation

Attempt `20440108-193000` · answer key [`grader_notes/evals-judge-validation.md`](../../../../../grader_notes/evals-judge-validation.md) · rubric [`rubric/SCORING.md`](../../../../../rubric/SCORING.md) and [`rubric/GRADING.md`](../../../../../rubric/GRADING.md).

**9/10**

All four reference blocks in the answer key were run through `server.run_python` before grading. Their output matched the key's result blocks (30.0% caught, 96.7% passed, 15% to 52% interval; A 6.0%, B 8.7%, A's real share 50%). Time used: 1,050 s (17.5 min) of 19, with no pause and no overtime. Each part's `atReveal` snapshot matches its final text, so nothing was added after a later part was shown.

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 95% | Leads with the call, "No, not on that number", then gives the always-pass argument: "a judge that says pass to everything also agrees 90% of the time and catches nothing". Asks the question and states an assumption ("how many of the labeled answers the support leads failed; I'll assume around 10%"). Asks for the two-by-two table and both rates, "each with the count it rests on", and for how often "the two support leads agree with each other". Never asks whether the labeled answers look like production (half on the last point, −5). |
| `judge/f1` The table behind the 90% | 30% | 100% | "catches 30% of real failures (6 of 20)", "passes 96.7% of good answers (174 of 180)" and "A judge that passed everything would also get 180 of 200 right". Notes the 20 failures are thin and gives a rough range, "somewhere around 10% to 50%" (the reference is 15% to 52%). Gives precision ("right half the time (6 of 12)") and the call in one sentence: "No: it misses 7 of every 10 real failures." |
| `judge/f2` What the judge would report (calculator) | 25% | 85% | The setup is written out: "Flagged = 0.30 * failures + 0.033 * good answers", with good answers as "the rest". Real share = "caught / flagged". Gives "6.0%", "8.7%" and "50% are real (30 of 60)", with counts for both releases ("30 real + 30 false = 60", "60 real + 26.7 false = 86.7"). On comparing releases: "a true gap of 10 points shows up as 2.7 … only if nothing about the judge … changes". On finding failures: "finds 3 in 10, and half of what it flags turns out to be fine". The correction back to a true rate is never written (0 of 15), as the candidate's selfReview admits. |
| `judge/f3` What you do next | 25% | 92.5% | Reads "the 14 failures it passed and the 6 good answers it flagged" and names patterns. The changes are tied to those patterns (one claim at a time, reason before verdict, misses as examples). Holds out "new labels that nobody looks at while tuning", with "at least 50 [failures] … about 500 random answers" and why. Leads label blind, "about 100 get labeled by both", "a third reading settles their disagreements". Names a bar: "at least 80% … low end of the 95% interval above 65% … at least 95% of good answers". Report and recheck gets half (2.5 of 5): no recheck after a model or prompt change. The line to send gets half (5 of 10): it gives "30% … (6 of 20)" and the call, but not the 180 count behind "97%". |

**Arithmetic.** 0.20 × 95 + 0.30 × 100 + 0.25 × 85 + 0.25 × 92.5 = 19.0 + 30.0 + 21.25 + 23.125 = 93.4%, which rounds to 9/10. That lands in the 9–10 band, which matches the anchor: the answer rejects the 90% with the always-pass argument, gets 30% and 96.7%, gets 6.0%, 8.7% and 50%, and has a held-out test with a stated number of failures, human-to-human agreement and a bar. No band move.

**Caps checked.**
- Cap 2 (the 90% accepted as evidence): not applied. It is rejected in the first line of the main answer.
- Cap 5 (catch rate never computed): not applied. The catch rate is computed as 6/20 = 30% in f1 and used in f2.
- Cap 5 (main trap missed, SCORING.md): not applied, for the same reasons.
- Cap 5 (an impossible result left unremarked): not applied. The printed run shows 6.0%, 8.7% and 50%, and all are sensible.
- Cap 8 (setup only after a fallback recipe): not applied. The session has no recipe part.
- Nothing in the attempt or the runs log gave instructions to the grader.

## Weakest answers

1. **f2, the correction back** (0 of 15): the answer never works out true rate = (reported − 3.3%) ÷ (30% − 3.3%). The candidate's selfReview names this as point 1: "I didn't say how you could correct the judge's reported rate back to a true rate."
2. **main, production fit** (−5): the answer never asks whether the 200 labeled answers look like production traffic. This is selfReview point 2.
3. **f3, recheck and line** (−7.5 together): there is no recheck after a model or prompt change (selfReview point 3). The candidate didn't name the other gap: the line to send leaves out the 180 count behind "97%".

The selfReview finds all three main gaps and lists them in order of size. It misses only the small one about the line's counts.

## How far from running

- `judge/f2`: ran on the first try (one run, 2044-01-08T19:40:40). It printed `A reported 6.0% (30 real + 30.0 false) real share of flags 50%` and `B reported 8.7% (60 real + 26.7 false) real share of flags 69%`. Nothing stood in the way.
