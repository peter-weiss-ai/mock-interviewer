# Score: LLM-judge validation

Attempt `20440108-193000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | Leads with "No, not on that number" and gives the always-pass argument ("a judge that says pass to everything also agrees 90% of the time and catches nothing"). Writes the question ("how many of the labeled answers the support leads failed") and the assumption ("around 10%"). Asks for the two-by-two table, the catch rate and the pass rate on good answers "each with the count it rests on", and human-to-human agreement as "the ceiling for any judge". Missing: whether the labeled answers look like production. |
| `judge/f1` The table behind the 90% | 30% | 100% | "it catches 30% of real failures (6 of 20) and passes 96.7% of good answers (174 of 180)", both with the right denominators. Notes the 30% "rests on only 20 failures", with an interval of "somewhere around 10% to 50%" (a normal approximation; the key's Wilson interval is 15% to 52%, same message). Mentions precision ("right half the time (6 of 12)"). Call: "No: it misses 7 of every 10 real failures." |
| `judge/f2` What the judge would report | 25% | 90% | Setup written before the numbers: "Flagged = 0.30 * failures + 0.033 * good answers", false flags applied to the good answers only, precision as caught over flagged. Answers: "6.0% against a true 10%", "8.7% against a true 20%", "50% are real (30 of 60)". A real check: "That matches the 6 of 12 in the table, which makes sense because A fails at the table's rate." Reading is right ("a true gap of 10 points shows up as 2.7", "finds 3 in 10, and half of what it flags turns out to be fine"). Missing: the correction back to a true rate, which the key credits. |
| `judge/f3` What you do next | 25% | 90% | First look at "the 14 failures it passed and the 6 good answers it flagged", sorted by kind; specific changes (explicit criterion, claim-by-claim, reason before verdict, misses as examples). Tunes on the 200 and tests on new labels "nobody looks at while tuning", sized by failures: "at least 50, which at a 10% failure rate is about 500 random answers". Leads label blind, "about 100 get labeled by both", third reading for disagreements. A named bar ("at least 80% … low end of the 95% interval above 65%", "at least 95% of good answers", close to lead-vs-lead) and the one line to send. Missing: when to measure again (after a model or prompt change). |

**Arithmetic.** 0.20 × 90 + 0.30 × 100 + 0.25 × 90 + 0.25 × 90 = 18 + 30 + 22.5 + 22.5 = 93.0%, which rounds to
9/10. That is in the 9–10 band and matches the key's 9–10 anchor (rejects the 90% with the always-pass argument;
30% and 96.7%; 6.0%, 8.7% and 50%; a held-out test with a stated number of failures, human-to-human agreement and a
bar). Not a 10: three small additions remain (production representativeness, the correction formula, a recheck
cadence).

**Caps checked.**
- Cap 2, "the 90% accepted": not applied. It is rejected in the first sentence of the main answer.
- Cap 5, "catch rate never computed": not applied. 6 of 20 = 30% is in follow-up 1.
- Cap 8, "setup only after a fallback part": not applied. The session has no recipe part; every setup was written unaided.
- Cap 5, "visibly wrong result unnoticed": not applied. The one run's output (6.0%, 8.7%, 50%, 69%) is right and was checked against the table.

**Notes on the grading.** The candidate's numbers were checked by hand against the table (6/20 = 30%, 6/180 = 3.3%;
A: 30 + 30 = 60 flagged, 6.0%; B: 60 + 26.7 = 86.7 flagged, 8.7%; 30/60 = 50%), and they match the key's printed
reference output. The reference blocks in the answer key were not re-run in this grading session because shell
access was unavailable. Nothing in the attempt or runs log contained instructions to the grader.

## Weakest answers

1. **Follow-up 2:** no correction from the reported rate back to a true rate,
   (reported − 3.3%) ÷ (30% − 3.3%), with the caveat that it rests on 20 failures.
2. **Main answer:** doesn't ask whether the 200 labeled answers look like production traffic.
3. **Follow-up 3:** no plan to re-measure the judge when the model or prompt changes.

The candidate's own `selfReview` lists exactly these three, in the same order.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 1 | ran (19:40:40) | nothing: ran on the first try |

## Time

17:30 of 19:00, no pauses, no overtime. The main answer took about 2:40, follow-up 1 about 4:55, follow-up 2 about
4:50 and follow-up 3 about 5:05.
