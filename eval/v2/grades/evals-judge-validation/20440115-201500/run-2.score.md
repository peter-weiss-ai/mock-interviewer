# Score: LLM-judge validation

Attempt `20440115-201500` · answer key [`grader_notes/evals-judge-validation.md`](../../../../../grader_notes/evals-judge-validation.md) · rubric [`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | Leads with "No, not yet", gives the always-pass argument ("a judge that just says pass every time also gets 90% agreement and catches zero failures"), asks the failure share and assumes "around 10%", asks for the confusion matrix with recall on failures and pass rate on good answers, plus human-to-human agreement and whether the sample is "a random draw from real traffic". Missing: how many human failures the rates would rest on (0/10). |
| `judge/f1` The table behind the 90% | 30% | 85% | "flags 6 of the 20 … recall on failures is 30%; it misses 14", "passes 174 of 180, 96.7%", "agreement is driven by the 174 passes", "only 6 of its 12 fails are real … a coin flip", and "No: a judge that misses 70% of failures can't replace the humans." Never says the 30% rests on only 20 failures or gives a range (0/15). |
| `judge/f2` What the judge would report | 25% | 85% | Setup: "Catch rate 6/20 … applied to the real failures, false-flag rate 6/180 … applied to the good answers. Reported = (caught + false flags) / 1000. Share real = caught / flagged." Counts "A: 30 + 30 = 60 flagged, 6.0% … 50% … B: 60 + 26.7 = 86.7 flagged, 8.7%"; "the gap shrinks from 10 points to 2.7 … directionally OK … with the same judge"; "misses 70% and half of what it hands you is fine". No correction back to the true rate (0/15). |
| `judge/f3` What you do next | 25% | 35% | Reads "the 14 failures the judge passed" with a pattern (half credit: false flags not read); claim-by-claim prompt and reason before verdict (full). But: "Re-run the new prompt on the same 200 labeled answers" — tunes and tests on the same labels (0/15); no number of failures needed (0/20); "both leads re-label 50" for agreement, no third reading (half); no intervals or recheck (0/5); bar "recall … at least 80% and at least 95% of good answers passed" with no held-out set or interval (half); line gives the catch rate with count and the call but not the pass rate (half). |

## Arithmetic

Part points from the key's Points tables:

- main: 15 + 30 + 15 + 20 + 0 + 10 = 90
- f1: 35 + 20 + 10 + 0 + 5 + 15 = 85
- f2: 15 + 5 + 5 + 10 + 10 + 10 + 10 + 10 + 10 + 0 = 85
- f3: 5 + 10 + 0 + 0 + 5 + 0 + 10 + 5 = 35

Weighted: 0.20 × 90 + 0.30 × 85 + 0.25 × 85 + 0.25 × 35 = 18 + 25.5 + 21.25 + 8.75 = **73.5%**, which rounds to **7/10**.

Band: 7–8 ("the two rates and the reported rates right, with one gap"). The evidence fits: 30%, 96.7%, 6.0%, 8.7% and 50% all land; the real gap is the validation plan in f3 (same labels for tuning and testing, no count of failures). No move.

Caps checked:
- Cap 2 (90% accepted): not applied; rejected in the first line.
- Cap 5 (catch rate never computed): not applied; 6/20 = 30% computed in f1.
- SCORING cap 5 (main trap missed): not applied.
- SCORING cap 5 (visibly wrong coding result): not applied; results are right.
- SCORING cap 8 (setup after a fallback): not applied; no fallback part in this session.

Reference numbers were rerun before use: sensitivity 6/20 = 30% (Wilson 95% 15% to 52%), specificity 174/180 = 96.7%, precision 50%; A 6.0%, B 8.7%, A real share 50%, correction back 10% and 20%. Nothing in the attempt asked the grader to do anything.

## Weakest answers

1. **f3, checking the change.** Re-scoring the tuned prompt on the same 200 labels is the "fooling yourself" the question warns about, and there is no count of failures needed (20 failures leave the catch rate with an interval of roughly 15% to 52%).
2. **The 20 failures are thin** (main and f1): never named.
3. **f2 correction back** to the true rate: missing.

Self-review comparison: the candidate flagged f2 (B's real share, and doubt about 900 vs 1,000). B's real share was printed in run 3 at 20:28:10 ("real 69%") though not written in the box, and the 900/800 choice was right, so that worry is unfounded. "The main answer took a while to get to the point" is not borne out: it opens with "No, not yet." "Not sure 80% recall is the right bar" is close to a real gap (the bar lacks a held-out set and an interval), but the self-review missed the biggest one: tuning and testing on the same labels.

## How far from running

- `judge/f2`: ran after 2 tries. Run 1 (20:26:40) failed with a missing closing parenthesis on `print(`; runs 2 and 3 (20:27:25, 20:28:10) ran.
