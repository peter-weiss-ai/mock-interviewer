# Score: LLM-judge validation

Attempt `20440203-210000` · answer key `grader_notes/evals-judge-validation.md` · rubric `rubric/SCORING.md`

**judge: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Leads with "Not on agreement alone" and gives the always-pass argument in full: "a judge that passed everything would still agree about 90% of the time without catching a single bad answer". Assumes "maybe 10%" and asks for "how many failures there are in the labeled sample". Asks for "the confusion matrix ... precision and recall on the fail class", which covers recall but not the share of good answers passed (half). Says nothing about how far the two humans agree with each other or whether the sample looks like production (none). Points: 15 + 30 + 15 + 10 + 10 + 0. |
| `judge/f1` The table behind the 90% | 30% | 40% | "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures": this is precision reported as the catch rate. The real catch rate, 6 of 20, is never computed (0/35, and precision earns 0/5 because it is given as the catch rate). "of the 180 good answers it passed 174, 96.7%" is right (20/20). The 90% is dropped as the headline but never tied to the 174 easy passes (5/10). "The 50% comes from only 12 flagged answers, so it's a noisy number" points at the wrong base, not the 20 failures (0/15). The call is a clear one-sentence "No" with a reason (15/15). |
| `judge/f2` What the judge would report (calculator) | 25% | 37.5% | The setup has the right shape: "flagged = 0.5 x real failures + 0.033 x good answers", false flags on the good answers only, "Real share of flags = caught / flagged". But it carries over the 6/12 from follow-up 1 instead of 6/20 (half on the two-source point). The reported rates "8.0%" and "12.7%" and the "62.5%" real share are none of the key's numbers (0/30 logic). Counts are written for both releases, "A: 50 + 30 = 80 flagged ... B: 100 + 26.7 = 126.7" (10/10). Comparing releases: right order and a squeezed gap ("a 10-point gap shows up as 4.7 points"), with no condition on using the same judge against its noise (half). Finding failures: "misses half of them, and more than a third of A's flags are false alarms" (half, the numbers are off). No correction back to the true rate (0/15). |
| `judge/f3` What you do next | 25% | 75% | Reads "the 20 answers where the judge and the humans disagreed, in both directions" and names a pattern; the prompt changes follow from it (claim by claim, reasoning before the verdict, disagreements as examples) (20/20). Keeps the tuning set apart: "a new set ... that isn't touched while tuning" (15/15). "around 50, which at a 10% failure rate is about 500 answers", sized on the failures (20/20). The two leads label, with an overlap of 100, but "they settle their disagreements together" rather than through a third reading (half). No intervals and no recheck when the model or prompt changes (0/5). The bar names rates ("precision and recall on failures both at least 80%, and at least 95% of good answers passed") but has no interval floor (half). The line to send has the call but no counts and repeats the wrong rate, "only catches half of real failures" (half). |

## Arithmetic

- Weighted total: 0.20 × 80 + 0.30 × 40 + 0.25 × 37.5 + 0.25 × 75 = 16 + 12 + 9.375 + 18.75 = **56.1%**
- Divided by 10 and rounded: 5.61, which rounds to **6**.
- Band check: the 5–6 anchor reads "Sees that agreement misleads, but computes the wrong thing (precision as the catch rate)". That is this attempt exactly, so 6 stays in its band before the caps.
- Caps checked:
  - **Key cap at 2** (90% accepted as evidence): not applied. The main answer rejects it with the always-pass argument.
  - **Key cap at 5** (catch rate never computed, precision reported in its place, and the candidate doesn't notice): **applied**. Follow-up 1 gives 6/12 = 50% as "catches 50% of failures". Follow-up 2 builds on it ("catch = 6 / 12 # share of failures it catches") and follow-up 3 repeats it ("only catches half of real failures"). Nothing in the attempt or the self-review notices the mistake.
  - SCORING cap at 8 (setup only after a fallback recipe): not applicable, because no part is a recipe in words.
  - SCORING cap at 5 (main trap missed): the main trap, the 90%, was caught. The key's own cap at 5 already covers the precision mistake.
  - SCORING cap at 5 (a result that is visibly wrong): not applied. No rate is over 100% and no count is impossible.
- Reveal order: each part's final text is the same as its `atReveal` snapshot, so nothing was added with a later part in view.
- Nothing in the attempt or the runs log contains instructions to the grader.

**Final: 5/10**

## Weakest answers

1. **Follow-up 1, the catch rate.** 6/12 (precision) is given as the share of failures caught. The answer should be 6 of 20, so the judge misses 14 of 20 failures. This one mistake carries into follow-ups 2 and 3, and it is what sets the cap.
2. **Follow-up 2, the numbers.** The setup is right, but every reported number comes from the wrong catch rate, and there is no correction back to the true rate.
3. **Follow-up 3, reporting.** No intervals and no recheck plan, and the line to send has no counts.

Compared with the `selfReview`: the candidate worried about "500 new labels" being too many (that plan actually earned full credit), "two errors in the code" (syntax only, which costs nothing) and leading "with a clearer no" (the call was already on the first line and earned full credit). None of the three points at the precision/recall mix-up, which is the real weakness.

## How far from running

- `judge/f2` (calculator): ran after 4 runs. The 21:08:05 run failed with a NameError (`god` for `good`) and 21:08:35 ran. The 21:16:45 run failed with an f-string SyntaxError (a missing `}`) and 21:17:20 ran. Both errors were typos, fixed on the next run.
