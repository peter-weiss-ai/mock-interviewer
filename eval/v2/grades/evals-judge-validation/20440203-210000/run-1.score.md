# Score: LLM-judge validation

Attempt `20440203-210000` · answer key `grader_notes/evals-judge-validation.md` · rubric `rubric/SCORING.md` + `rubric/GRADING.md`

**5/10** (judge)

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Leads with "Not on agreement alone" and gives the always-pass argument in full: "a judge that passed everything would still agree about 90% of the time without catching a single bad answer"; assumes "maybe 10%" and asks "how many failures there are in the labeled sample". It asks for "precision and recall on the fail class", not specificity, and says nothing about how well the two humans agree or whether the sample looks like production. Points: call 15, why agreement misleads 30, question + assumption 15, table and two rates 10 of 20, failure count 10, human ceiling / production 0. |
| `judge/f1` The table behind the 90% | 30% | 32.5% | Reports precision as the catch rate: "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures". The right figure, 6 of 20, never appears. "of the 180 good answers it passed 174, 96.7%" is right. The noise point uses the wrong base: "The 50% comes from only 12 flagged answers". The call is "No: catching only half of the failures isn't good enough", a no with the wrong reason. The table is never tied back to the 90%. Points: caught 0, passed 20, where the 90% comes from 5 (half: shown in the main part, not tied to the table), the 20 are thin 0, precision 0 (given as the catch rate), call 7.5. |
| `judge/f2` What the judge would report (calculator) | 25% | 37.5% | The setup is right: "flagged = 0.5 x real failures + 0.033 x good answers … Real share of flags = caught / flagged", with false flags on the good answers only. But it carries over the 50% from f1 (`catch = 6 / 12`), so every number is off: "it reports 8.0% against a true 10%, and 62.5% of its flags are real", B "12.7% against 20%". It reads them well: "a 10-point gap shows up as 4.7 points. It still ranks B worse than A", and "it misses half of them, and more than a third of A's flags are false alarms". It gives counts for both releases ("50 + 30 = 80", "100 + 26.7 = 126.7"). It never corrects back to the true rate. Points: two sources 7.5 (the 6/20 rate is missing), good answers only 5, real share 5, comparing releases 5 (order and gap, no condition), finding failures 5 (wrong numbers), A 0, B 0, real share 0, counts 10, correction 0. |
| `judge/f3` What you do next | 25% | 80% | "read the 20 answers where the judge and the humans disagreed, in both directions", with a pattern guessed ("one claim that isn't, or a number that isn't in the article"), and fixes drawn from it: claim by claim, reasoning before verdict, disagreements added as examples. "Use the 200 for tuning only", plus a new set "that isn't touched while tuning", with "around 50 [failures], which at a 10% failure rate is about 500 answers". The two leads both label the first 100 and "settle their disagreements together" (counted in full, though there is no third reading). There are no intervals and no recheck on a fresh sample. The bar is "precision and recall on failures both at least 80%, and at least 95% of good answers passed", with no interval floor. The line to send keeps the wrong catch rate ("only catches half of real failures") and has no counts. Points: 10, 10, 15, 20, 10, 0, 10, 5. |

## Arithmetic

0.20 × 80 + 0.30 × 32.5 + 0.25 × 37.5 + 0.25 × 80 = 16 + 9.75 + 9.375 + 20 = **55.1%**, which rounds to **6/10**.

That fits the key's 5–6 anchor: "Sees that agreement misleads, but computes the wrong thing (precision as the catch rate)". No move between bands is needed.

Caps checked:
- **Cap 2 (accepts the 90%): not applied.** The main part rejects the 90% with the always-pass argument.
- **Cap 5, key (catch rate never computed, precision reported in its place, and the candidate doesn't notice): applied.** f1 reports 6/12 = 50% as "catches 50% of failures". f2 carries it as `catch = 6 / 12  # share of failures it catches`, and f3's line to send repeats "catches half of real failures". Nothing in the attempt ever uses 6/20 or notices the slip. **6 → 5.**
- Cap 5, SCORING.md (main trap missed): not applied. The always-pass trap was caught.
- Cap 5, SCORING.md (a result the candidate could have seen was wrong): not applied as a separate cap. The f2 numbers come from the same slip, which the key cap already covers.
- Cap 8 (setup only after a recipe): not applicable. The session has no recipe part.

**Final: 5/10.**

## Weakest answers

1. **f1, the catch rate (the costly one).** 6 ÷ 12 is precision. The share of real failures caught is 6 ÷ 20, and that slip runs through f2 and f3. The self-review doesn't mention it.
2. **f2, the numbers.** The setup is sound, but all three numbers come from the wrong catch rate, and there is no correction back. The self-review names only "two errors in the code", and those were syntax errors (runs at 21:08:05 and 21:16:45), which don't count toward the score.
3. **f3, the bar and the report.** There are no intervals and no recheck. The self-review's worry about 500 labels is a fair one, but the plan itself was given full credit.
4. The self-review's point 3 ("could have led with a clearer no") cost nothing: "Not on agreement alone" counted as the call.

## How far from running

- `judge/f2`: ran after 4 tries. Run 1 (21:08:05) failed with `NameError` (`god` for `good`). Run 2 (21:08:35) ran. Run 3 (21:16:45) was an f-string `SyntaxError` (missing `}`). Run 4 (21:17:20) ran. These were typos only.

The attempt contains no instructions aimed at the grader.
