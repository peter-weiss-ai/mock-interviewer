# Score: LLM-judge validation

Attempt `20440203-210000`, scored against `grader_notes/evals-judge-validation.md` and `rubric/SCORING.md`.

**judge: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 85% | It starts with the call, "Not on agreement alone", and makes the always-pass argument: "a judge that passed everything would still agree about 90% of the time without catching a single bad answer". It states an assumption ("maybe 10% of answers") and asks for "the confusion matrix…, precision and recall on the fail class… and how many failures there are in the labeled sample". It doesn't mention agreement between the two humans or whether the sample looks like production, and "If both are high" names no bar. |
| `judge/f1` The table behind the 90% | 30% | 40% | It reads precision as the catch rate: "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures". The real catch rate is 6 of the 20 human failures, and the attempt never computes it. Specificity is right: "of the 180 good answers it passed 174, 96.7%". The noise caveat is tied to the wrong denominator ("comes from only 12 flagged answers") rather than to the 20 failures. The "No" is the right call, but it rests on the wrong number ("catching only half"). |
| `judge/f2` What the judge would report | 25% | 65% | The setup has the right structure: "flagged = 0.5 x real failures + 0.033 x good answers", false flags applied only to the good answers, and "Real share of flags = caught / flagged". The 0.5 is carried over from the f1 mistake (code comment: `catch = 6 / 12 # share of failures it catches`), so every number is off: "8.0% against a true 10%", "12.7% against 20%", "62.5% of its flags are real". The reading is sound: it under-reports, "a 10-point gap shows up as 4.7 points", it "still ranks B worse than A", and "it can't be the only filter". It doesn't notice that 62.5% of A's flags being real contradicts the 50% precision it measured in f1. |
| `judge/f3` What you do next | 25% | 80% | First look: it reads "the 20 answers where the judge and the humans disagreed, in both directions". Changes: claim-by-claim checking, "reasoning before the verdict" and examples taken from the disagreements. Testing: "Use the 200 for tuning only", a fresh held-out set, "around 50 [failures], which at a 10% failure rate is about 500 answers", and both leads label 100 of those to measure how well they agree with each other. Bar: "recall on failures… at least 80%, and at least 95% of good answers passed". Gaps: no intervals or floor on the bar, and the line to send repeats the wrong number ("only catches half of real failures"). |

## Arithmetic

- 0.20 × 85 + 0.30 × 40 + 0.25 × 65 + 0.25 × 80 = 17 + 12 + 16.25 + 20 = **65.25%**, which rounds to **7/10**.
- Band check: the answer key's 5–6 anchor reads "Sees that agreement misleads, but computes the wrong thing (precision as the catch rate)…". The evidence fits that band, and the cap below brings the score there anyway.
- Caps:
  - **Cap 8 (setup only after a recipe):** not applied. This session has no recipe part.
  - **Key cap 2 / rubric cap 2 (accepts the 90%):** not applied. The main answer rejects the 90% with the always-pass argument.
  - **Key cap 5 (the catch rate is never computed because precision is reported in its place, and the candidate doesn't notice):** **applied.** f1 reports 6/12 = 50% as "catches 50% of failures". f2 uses it (`catch = 6 / 12`), and f3's line to the team repeats it. Nothing in the attempt names 6/20 or 30%. In f3 the candidate correctly counts "the 20 answers where the judge and the humans disagreed" (6 + 14) but never links the 14 misses to the catch rate.
  - **Rubric cap 5 (the main trap missed):** not applied. The always-pass trap is caught in the main answer.
  - **Rubric cap 5 (a visibly wrong coding result):** not applied on its own terms. The f2 output is consistent with its inputs, and the input error is already covered by the key cap above.
- **Final: 5/10.**
- The attempt contains no instructions to the grader.
- The reference blocks in the answer key were run through `server.run_python`, and their output matches the key: sensitivity 6/20 = 30.0% (95% interval 15% to 52%), specificity 96.7%, reported rates 6.0% and 8.7%, and 50% real share for A.

## Weakest answers

1. **f1, the catch rate.** The answer divides by the judge's 12 flags instead of the humans' 20 failures. This one error runs through f2 and the line in f3. It costs the most points and triggers the cap.
2. **f2, the numbers.** The setup is right, but all three numbers follow from the 0.5. The 62.5% real share for A should have prompted a sanity check against the 50% precision from f1.
3. **f3, the bar.** It has no interval or floor. Precision is listed as a bar next to recall.

Compared with the candidate's `selfReview`: they flagged "500 new labels" as possibly unrealistic. That plan is actually well grounded, because it sizes the sample by the number of failures. They flagged the code errors in f2, which are syntax only and don't affect the score. They flagged the main answer as not leading with "a clearer no". That is a small point, since the answer does start with the call. The self-review misses the real problem, the catch-rate denominator in f1.

## How far from running

- `judge/f2` (calculator): it ran on the 2nd try, after a NameError (`god` for `good`, 21:08:05; it ran at 21:08:35). The longer version then failed with an f-string SyntaxError (a missing `}`, 21:16:45) and ran at 21:17:20. That makes 4 runs, 2 of them errors, both typos.
