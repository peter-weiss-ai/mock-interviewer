# Score: LLM-judge validation

Attempt `evals-judge-validation/20440108-193000`, scored against `grader_notes/evals-judge-validation.md` and `rubric/SCORING.md`.

**judge: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 95% | Leads with "No, not on that number", gives the always-pass argument ("a judge that says pass to everything also agrees 90% of the time and catches nothing"), asks "how many of the labeled answers the support leads failed" and assumes "around 10%", asks for the two-by-two table and both rates "each with the count it rests on", and the leads' agreement as "the ceiling for any judge". Production fit of the sample is not asked (half on the last point: 15+30+15+20+10+5). |
| `judge/f1` The table behind the 90% | 30% | 100% | "it catches 30% of real failures (6 of 20)" and "passes 96.7% of good answers (174 of 180)"; "A judge that passed everything would also get 180 of 200 right"; "The 30% rests on only 20 failures ... somewhere around 10% to 50%" (a rough range, close to the reference 15% to 52%); "right half the time (6 of 12)"; call: "No: it misses 7 of every 10 real failures." |
| `judge/f2` What the judge would report (calculator) | 25% | 85% | Setup: "Flagged = 0.30 * failures + 0.033 * good answers", good answers = "the rest", real share = "caught / flagged". Numbers: "6.0% against a true 10%", "8.7% against a true 20%", "50% are real (30 of 60)", with counts for both releases ("30 real + 30 false = 60", "60 real + 26.7 false = 86.7"). Meaning: "a true gap of 10 points shows up as 2.7 ... only if nothing about the judge or how it's run changes"; "finds 3 in 10, and half of what it flags turns out to be fine". The correction back to a true rate is missing (0 of 15). Approach 45/45, logic 30/30, check 10/25. |
| `judge/f3` What you do next | 25% | 97.5% | Reads "the 14 failures it passed and the 6 good answers it flagged" for patterns (half-supported claim, a number or date, a different article); changes tied to them (explicit criterion, claims one at a time, reason before verdict, misses as examples); tunes on the 200 and measures "on new labels that nobody looks at while tuning"; "at least 50 [failures], which at a 10% failure rate is about 500"; two leads label blind, "about 100 get labeled by both", "a third reading settles their disagreements"; bar "at least 80% ... low end of the 95% interval above 65% ... at least 95% of good answers"; line "catches 30% of real failures (6 of 20) and passes 97% of good answers: not ready". No recheck after a model or prompt change (half on report and recheck: 2.5 of 5). |

## Arithmetic

0.20 × 95 + 0.30 × 100 + 0.25 × 85 + 0.25 × 97.5 = 19 + 30 + 21.25 + 24.375 = **94.6%**, which rounds to **9/10**.

- Band: 9–10. It matches the 9–10 anchor: rejects the 90% with the always-pass argument; 30% and 96.7%; 6.0%, 8.7% and 50%; a held-out test with a stated number of failures, human-to-human agreement and a named bar. Not a 10: the correction back to a true rate, the production-fit question and a recheck schedule are missing.
- Cap at 2 (90% accepted as evidence): not applied; the first line rejects it.
- Cap at 5 (catch rate never computed): not applied; 6 of 20 = 30% is computed in f1.
- Cap at 5 (main trap missed): not applied.
- Cap at 5 (a result that could be seen to be wrong): not applied; the one run's output (19:40:40) matches the numbers written in the Think out loud box.
- Cap at 8 (setup only after a fallback recipe): not applicable; the session has no recipe part. Every answer was already in its `atReveal` snapshot when the next part was shown.
- Nothing in the attempt or runs log asks the grader to do anything.

Reference answers in the key were run through `server.run_python` and gave the key's outputs (30.0%, 96.7%, 6.0%, 8.7%, 50%).

## Weakest answers

1. f2: no correction from the reported rate back to the true rate (15 points of that part). The candidate's `selfReview` names this first: "I didn't say how you could correct the judge's reported rate back to a true rate."
2. main: no question about whether the 200 labeled answers look like production. The self-review names this too.
3. f3: no recheck when the model or prompt changes. The self-review names this as well.

The self-review matches the grader's three gaps exactly.

## How far from running

- `judge/f2`: ran on the first try (1 run, 19:40:40). Not part of the score.

Time used: 1,048.9 seconds on the question (about 17.5 of 19 minutes), no overtime, no pauses.
