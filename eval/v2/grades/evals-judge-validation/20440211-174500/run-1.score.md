# Score: LLM-judge validation

Attempt `evals-judge-validation/20440211-174500`, scored against `grader_notes/evals-judge-validation.md` and `rubric/SCORING.md`.

**2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 32.5% | Opens with the wrong call, "Probably yes. 90% is a strong result" (call 0/15), and never says why agreement misleads (0/30). Credit for asking "how many of the labeled answers the humans failed" with no assumed rate (half, 7.5/15), for asking for "the two-by-two table" but neither rate (half, 10/20), for the failure count without tying it to the rates (half, 5/10), and full credit for both human-to-human agreement ("how often the two support leads agree with each other") and production fit ("a random sample of real answers rather than hand-picked ones") (10/10). |
| `judge/f1` The table behind the 90% | 30% | 0% | "The table mostly backs up the 90%". The 14 misses are read as the judge being "a bit more lenient", not as a 6-of-20 catch rate. No 30%, no 96.7%, the 90% stays the headline ("I'd report the 90% agreement together with that lean"), nothing about the 20 failures being few, no precision. The call is "Yes, with a spot check" (0/15). |
| `judge/f2` What the judge would report | 25% | 0% | The setup takes the 90% agreement as the catch rate: "I'll assume it gets 90% of the real failures … Reported failure rate = 0.9 * true rate." There are no false flags and no 6/20 or 6/180. It reports "A: 9.0%, B: 18.0%" against the key's 6.0% and 8.7%, and "about 90% should be real failures" against the key's 50%. It calls the judge "fine for comparing releases … and for finding failures to fix". Every point is none, including the check (no counts, no correction). |
| `judge/f3` What you do next | 25% | 50% | Reads "the 20 answers where it disagreed" for a pattern ("one small claim that isn't" supported) (10/10). The changes come from that pattern: an explicit criterion, "explain its reasoning before giving the verdict", examples from the 20 (10/10; the "bigger model" idea adds nothing). A fresh set of 150 "that I don't look at while tuning" (15/15). The 150 labels have no link to the number of failures (half, 10/20). "Both label all 150" so their agreement is measured, but nothing settles disagreements (half, 5/10). No intervals and no recheck (0/5). The bar is "95% agreement" (0/20) and the line to send repeats agreement, "matches the support leads on 90% of answers" (0/10). |

## Arithmetic

0.20 × 32.5 + 0.30 × 0 + 0.25 × 0 + 0.25 × 50 = 6.5 + 0 + 0 + 12.5 = **19.0%**, which rounds to 2/10.

- **Band:** 1–2 ("Accepts the 90%"). The evidence fits, so the score doesn't move.
- **Cap at 2** (the 90% is accepted as evidence that the judge works and the rest builds on it): **applies**. Main says "Probably yes", f1 says "Yes", f2 uses 0.9 as the catch rate, and f3's bar and line are both agreement. The score is already 2, so the cap doesn't lower it.
- **Cap at 5** (the catch rate is never computed and the candidate doesn't notice): applies as well. 6/20 never appears, and the selfReview only says "wasn't sure how to use the table". The 2 cap is lower, so this one doesn't bind.
- **Cap at 8** (setup after a fallback recipe): doesn't apply. No part in this session is a recipe.
- **Cap at 5** (a coding result that is visibly wrong): doesn't apply on its own terms. f2's 9.0% and 18.0% aren't impossible values. They are covered by the caps above.
- No instructions to the grader were found in the attempt or the runs log.

## Weakest answers

1. **f2:** 0.9 × true rate, with the 90% agreement used as the catch rate and false flags left out.
2. **f1:** the table read as backing up the 90%, and no catch rate (6/20 = 30%).
3. **main:** "Probably yes", with no argument that a judge that always passes also agrees 90%.

The candidate's selfReview names f2 first ("wasn't sure how to use the table for the two releases, so I went with the 90%"), which matches. Their second point, "Should have given kappa in follow-up 1", misses the real f1 gap, which is the catch rate and not kappa. Their third, "150 fresh labels might be on the small side", is right as far as it goes, but they don't connect it to how many failures 150 labels would include.

## How far from running

- `judge/f2`: ran on the first try (17:51:10). It was run again at 17:51:40 only to format the output as percentages. Nothing stood in the way.
