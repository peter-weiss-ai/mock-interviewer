# Score: LLM-judge validation

Attempt `20440211-174500`, scored against `grader_notes/evals-judge-validation.md` and `rubric/SCORING.md`.

**judge: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 32.5% | Opens "Probably yes. 90% is a strong result" (call: none; why agreement misleads: none). Asks "how many of the labeled answers the humans failed" with no assumed rate (half), wants "the two-by-two table" but names neither rate (half), the failure count not tied to the rates it would support (half), and names both "how often the two support leads agree with each other" and "a random sample of real answers rather than hand-picked ones" (full). 0 + 0 + 7.5 + 10 + 5 + 10. |
| `judge/f1` The table behind the 90% | 30% | 0% | "The table mostly backs up the 90%"; reports "the 90% agreement together with that lean". No catch rate (6/20), no share of good answers passed (174/180), no tie between the 90% and the easy passes, nothing on the 20 failures being thin, no precision. The call is "Yes, with a spot check". Every point none. |
| `judge/f2` What the judge would report (calculator) | 25% | 0% | Setup: "I'll assume it gets 90% of the real failures … Reported failure rate = 0.9 * true rate" — agreement used as the catch rate, no false-flag term, so the reported rates are essentially the true ones (A 9.0%, B 18.0%, printed in the 17:51:40 run). Real share "about 90%". Conclusion: "fine for comparing releases … and for finding failures to fix". No counts, no correction. Every point none. |
| `judge/f3` What you do next | 25% | 50% | Reads "the 20 answers where it disagreed" for a pattern ("mostly supported with one small claim that isn't") (full 10); changes tied to it: explicit criterion, reasoning before verdict, examples from the 20 (full 10; "a bigger model" adds nothing). "a fresh set of 150 answers that I don't look at while tuning" (full 15). 150 labels with no link to the number of failures (half 10). "Both label all 150", no third reading for disagreements (half 5). No intervals or recheck (0). Bar "at least 95% agreement" (none). Line restates "matches the support leads on 90% of answers" (none). |

## Arithmetic

0.20 × 32.5 + 0.30 × 0 + 0.25 × 0 + 0.25 × 50 = 6.5 + 0 + 0 + 12.5 = **19.0%**, which rounds to **2/10**.

- **Band:** 1–2 ("Accepts the 90%") fits the evidence; no move.
- **Cap 2 (key and SCORING.md), applied:** the 90% is accepted as evidence the judge works ("Probably yes", "mostly backs up the 90%", "Yes") and f2 and f3 build on it (0.9 × true rate; a 95%-agreement bar). The score is already 2, so the cap does not lower it.
- **Cap 5 (catch rate never computed), applies:** the catch rate is never computed and agreement is used in its place throughout without noticing. Not binding below the cap of 2.
- **Cap 8 (fallback recipe):** no recipe part in this session; not applicable.
- **Cap 5 (visibly wrong coding result):** the 9.0% / 18.0% is wrong but not impossible on its face; covered by the caps above anyway.
- No instructions to the grader were found in the attempt or runs log.

## Weakest answers

1. **f1 (0%)**: the table shows the judge catches only 6 of the 20 real failures, but the answer reads it as "a bit more lenient" and keeps the 90% as the headline with a "Yes".
2. **f2 (0%)**: built on the 90% as a catch rate, with no false flags.
3. **main (32.5%)**: "Probably yes" with no argument for why agreement misleads when failures are rare.

The self-review gets f2 right ("I went with the 90%"), but its other two points miss the main gap: kappa in f1 would be a partial fix, while the missing piece is the catch rate from the table. And the problem in f3 is not that 150 labels is "on the small side" but that the bar and the line are still agreement, with no count of failures.

## How far from running

- `judge/f2`: ran on the first try (17:51:10); re-run at 17:51:40 only to format the output.
