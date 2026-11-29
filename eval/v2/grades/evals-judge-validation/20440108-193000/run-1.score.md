# Score: LLM-judge validation

Attempt `20440108-193000` · answer key `grader_notes/evals-judge-validation.md` · rubric `rubric/SCORING.md`

**judge: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 95% | Leads with "No, not on that number", gives the always-pass argument ("a judge that says pass to everything also agrees 90% of the time"), asks "how many of the labeled answers the support leads failed" and assumes "around 10%", asks for the two-by-two table, the catch rate and the pass rate "each with the count it rests on", and names the leads' agreement as "the ceiling for any judge". Missing: whether the labeled answers look like production (half on the last point: 5 of 10). |
| `judge/f1` The table behind the 90% | 30% | 100% | "catches 30% of real failures (6 of 20) and passes 96.7% of good answers (174 of 180)"; "A judge that passed everything would also get 180 of 200 right, the same 90%"; "The 30% rests on only 20 failures ... somewhere around 10% to 50%" (reference interval 15% to 52%, a rough range is full credit); precision "right half the time (6 of 12)"; call "No: it misses 7 of every 10 real failures." |
| `judge/f2` What the judge would report (calculator) | 25% | 85% | Setup: "Flagged = 0.30 * failures + 0.033 * good answers ... Share of flags that are real = caught / flagged", good answers = "the rest". Numbers: "6.0% against a true 10%", "8.7% against a true 20%", "50% are real (30 of 60)". Counts for both releases ("30 real + 30 false = 60", "60 real + 26.7 false = 86.7"). Meaning: "a true gap of 10 points shows up as 2.7 ... only if nothing about the judge or how it's run changes"; "it finds 3 in 10, and half of what it flags turns out to be fine." Missing: the correction back to the true rate (0 of 15). Approach 45/45, logic 30/30, check 10/25. |
| `judge/f3` What you do next | 25% | 97.5% | Reads "the 14 failures it passed and the 6 good answers it flagged" for a pattern; changes tied to it (explicit criterion, claims one at a time, reason before verdict, misses as examples); "Tune only on the 200 we have, and measure on new labels that nobody looks at while tuning"; "at least 50 [failures] ... about 500 random answers" with the reason; the leads label blind, "about 100 get labeled by both", "a third reading settles their disagreements"; bar "at least 80% ... low end of the 95% interval above 65% ... at least 95% of good answers"; line "catches 30% of real failures (6 of 20) and passes 97% of good answers: not ready". Report and recheck half (2.5 of 5): intervals on the held-out set, but no recheck when the model or prompt changes. |

## Arithmetic

0.20 × 95 + 0.30 × 100 + 0.25 × 85 + 0.25 × 97.5 = 19 + 30 + 21.25 + 24.375 = **94.6%**, which rounds to **9/10**.
That sits in the 9–10 band and matches the anchor (rejects the 90% with the always-pass argument; 30% and 96.7%;
6.0%, 8.7% and 50%; held-out test with a stated number of failures, human-to-human agreement and a bar). Not a 10:
the correction back, production fit and a recheck trigger are left to add.

Caps checked:
- Cap 2 (90% accepted as evidence): not applied; rejected in the first line.
- Cap 5 (catch rate never computed): not applied; 6 of 20 = 30% computed in f1.
- Cap 5 (main trap missed): not applied.
- Cap 5 (visibly wrong coding result unnoticed): not applied; the printed results are right.
- Cap 8 (setup after a fallback recipe): not applicable; no recipe part in this session.

Nothing in the attempt or the runs log addressed the grader.

## Weakest answers

1. f2: no correction from the reported rate back to the true rate, (reported − 3.3%) ÷ (30% − 3.3%), and its caveat.
2. Main: never asks whether the 200 labeled answers look like production traffic.
3. f3: no trigger for remeasuring the judge (a model or prompt change).

The candidate's `selfReview` names these same three, in the same order of weight. It matches the grading.

## How far from running

- `judge/f2` (calculator): ran on the first try (one run, 19:40:40), and printed 6.0% / 50% for A and 8.7% / 69% for B.
