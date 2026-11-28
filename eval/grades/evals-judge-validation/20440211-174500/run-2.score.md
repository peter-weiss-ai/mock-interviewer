# Score: LLM-judge validation

Attempt `20440211-174500` · answer key `grader_notes/evals-judge-validation.md` · rubric `rubric/SCORING.md` + `rubric/GRADING.md`.

**2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 35% | Leads with the wrong call, "Probably yes. 90% is a strong result", and never gives the always-pass argument. It does earn credit for asking for "the two-by-two table … how many of the labeled answers the humans failed", a random sample, and "how often the two support leads agree with each other". |
| `judge/f1` The table behind the 90% | 30% | 15% | Reads the off-diagonal correctly ("14 are answers the humans failed and the judge passed"), but concludes "The table mostly backs up the 90%". The candidate never computes the catch rate (6/20) or the pass rate for good answers (174/180), and reports "the 90% agreement together with that lean" instead. For item 2 the answer is "Yes, with a spot check". |
| `judge/f2` What the judge would report (calculator) | 25% | 5% | Setup: "Reported failure rate = 0.9 * true rate", which uses agreement as the catch rate and leaves out the false flags. Results: "A: 9.0%, B: 18.0%" and "about 90% should be real failures", then "fine for comparing releases … and for finding failures to fix". The table is not used at all. |
| `judge/f3` What you do next | 25% | 40% | Credit for reading the 20 disagreements to find a pattern, tightening the prompt ("one unsupported claim fails the answer", reasoning before verdict, examples drawn from the misses), and "a fresh set of 150 answers that I don't look at while tuning" labeled by both leads, which gives human-to-human agreement. Weak points from the key: "try a bigger model", no count of failures, and the bar is "at least 95% agreement". The proposed line still says "matches the support leads on 90%". |

## Arithmetic

0.20 × 35 + 0.30 × 15 + 0.25 × 5 + 0.25 × 40 = 7 + 4.5 + 1.25 + 10 = 22.75%, which rounds to 2/10. That is in the 1–2 band ("Accepts the 90%"), so no band move is needed.

Caps checked:
- **Cap 2 (accepts the 90% and the rest builds on it): applied.** Main says "Probably yes", f1 says the table "mostly backs up the 90%" and answers "Yes", f2 multiplies by "agree = 0.9", and f3 sets the bar and the team line in terms of agreement.
- **Cap 5 (catch rate never computed and the candidate doesn't notice): applies too.** The candidate never computes 6/20, and the self-review does not catch it. Cap 2 is lower, so it governs.
- **Cap 8 (setup only after a fallback recipe):** not applicable. The session has no recipe part.
- **Cap 5 (a coding result that is visibly wrong):** covered by the caps above. The 9%/18% output is the agreement mistake carried through, not a separate slip.
- I found no instructions to the grader in the attempt or the runs log.

Final: **2/10**.

## Weakest answers

1. **f2.** The setup treats 90% agreement as the catch rate and ignores false flags, so 9.0%, 18.0% and "90% real" are all wrong. The self-review agrees: "wasn't sure how to use the table for the two releases, so I went with the 90%."
2. **f1.** The candidate saw the 14 misses but never turned them into "it catches 6 of 20 failures" and still answered yes. The self-review points instead to leaving out kappa, which is the "use kappa" weak answer in the key. The real gap is the catch rate.
3. **f3.** The bar is "95% agreement", with no count of failures in the test set. The self-review only says that "150 fresh labels might be on the small side". The number of failures in those labels is what matters (about 15 at a 10% failure rate).

## How far from running

- `judge/f2`: it ran on the first try (17:51:10). It was re-run at 17:51:40 only to format the output. Nothing stood in the way.
