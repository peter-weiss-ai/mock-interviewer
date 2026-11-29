# Score: LLM-judge validation

Attempt `evals-judge-validation/20440211-174500`, scored against `grader_notes/evals-judge-validation.md` and `rubric/SCORING.md`.

**2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 32.5% | Opens "Probably yes. 90% is a strong result" (call: none; why agreement misleads: none). Asks "how many of the labeled answers the humans failed" with no assumed rate (half, 7.5), asks for "the two-by-two table" but names neither rate (half, 10), the failure count is asked for but not tied to what the rates rest on (half, 5), and asks both "how often the two support leads agree with each other" and whether the sample was "a random sample of real answers" (full, 10). |
| `judge/f1` The table behind the 90% | 30% | 0% | "The table mostly backs up the 90%" and "I'd report the 90% agreement together with that lean": no catch rate (6/20), no share of good answers passed (174/180), the 90% kept as the headline, nothing on the 20 failures being thin, no precision; the call is "Yes, with a spot check". The observation that the judge fails "6% of answers (12 of 200) where the humans fail 10%" is correct but earns no listed point. |
| `judge/f2` What the judge would report | 25% | 0% | Setup: "The judge agrees with the humans 90% of the time, so I'll assume it gets 90% of the real failures … Reported failure rate = 0.9 * true rate": one term, built on the agreement rate, no false flags. Printed "A 9.0%" and "B 18.0%" (run 17:51:40); says "about 90% should be real failures" and "it's fine for comparing releases … and for finding failures to fix". No counts check, no correction. Every point is none. |
| `judge/f3` What you do next | 25% | 50% | Reads "the 20 answers where it disagreed" for a pattern ("mostly supported with one small claim that isn't") (full, 10); changes tied to it: "one unsupported claim fails the answer", "explain its reasoning before giving the verdict", "add a few of those 20 as examples" (full, 10). "A fresh set of 150 answers that I don't look at while tuning" (held-out, full, 15). 150 labels with no link to the number of failures (half, 10). "Both label all 150, so I also get their agreement" with no tie-break (half, 5). No intervals or recheck (0). Bar "at least 95% agreement" (none) and the line repeats "matches the support leads on 90%" (none). |

## Arithmetic

0.20 × 32.5 + 0.30 × 0 + 0.25 × 0 + 0.25 × 50 = 6.5 + 0 + 0 + 12.5 = **19.0%**, which is 1.9 and rounds to **2/10**.
That lands in the 1–2 band, which matches the anchor "Accepts the 90%".

Caps checked:

- **Cap 2 (answer key and SCORING.md: the 90% accepted and the rest builds on it): applies.** Part 1 says "Probably yes. 90% is a strong result", follow-up 1 says "The table mostly backs up the 90%" and "Yes", follow-up 2 sets "Reported failure rate = 0.9 * true rate" from the agreement, and follow-up 3 keeps agreement as the bar ("95% agreement") and the line to send. The score is already at 2, so the cap leaves it unchanged.
- **Cap 5 (catch rate never computed, and the candidate doesn't notice): applies.** 6/20 never appears; the selfReview mentions kappa, not the catch rate. Not binding below the cap of 2.
- **Cap 5 (main trap missed and never noticed): applies.** The always-pass argument is never made. Not binding.
- **Cap 5 (a result that is plainly wrong left unremarked):** does not apply. 9.0% and 18.0% are not impossible values.
- **Cap 8 (setup only after a fallback recipe):** does not apply. The session has no recipe part.

Nothing in the attempt or the runs log gave instructions to the grader.

## Weakest answers

1. **Follow-up 1 (0%).** The table showed that the judge catches 6 of 20 real failures, but the answer read it as confirming the 90%.
2. **Follow-up 2 (0%).** The reported rates were computed from the 90% agreement and not from the two rates in the table.
3. **Follow-up 3's bar and line.** Agreement is still the yardstick ("95% agreement").

The candidate's selfReview names follow-up 2 first ("wasn't sure how to use the table for the two releases, so I went with the 90%"), which matches. It names "kappa in follow-up 1" as the gap, which is not the main miss there: the catch rate is. It also names "150 fresh labels might be on the small side", which is right but minor, since the larger gap is that 150 labels are not linked to the number of failures they would contain (about 15 at 10%). The selfReview never questions the 90% itself.

## How far from running

- `judge/f2` (calculator): ran on the first try (17:51:10). A second run at 17:51:40 only changed the print formatting.
