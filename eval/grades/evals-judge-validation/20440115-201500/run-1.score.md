# Score: LLM-judge validation

Attempt `20440115-201500` · answer key `grader_notes/evals-judge-validation.md` · rubric `rubric/SCORING.md` and `rubric/GRADING.md`.

**judge: 8/10**

Time used: 1,130 s (about 18.8 of 19 minutes), no pauses, no overtime. Main 205 s, follow-up 1 315 s, follow-up 2 355 s, follow-up 3 255 s (from the `revealedAt`/`at` stamps and `finishedAt`).

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 92% | It leads with the call and gives the always-pass argument: "No, not yet… a judge that just says pass every time also gets 90% agreement and catches zero failures". It writes the question and an assumption ("what share of the labeled answers the humans failed; I'll assume around 10%"), and asks for "the confusion matrix", "recall on failures" and "the pass rate on good answers". It adds human-to-human agreement and "whether the labeled answers are a random draw from real traffic". The one gap: it never asks how many human failures the rates rest on. |
| `judge/f1` The table behind the 90% | 30% | 85% | Both rates are right, and so is what to report in place of 90%: "flags 6 of the 20… recall on failures is 30%; it misses 14", "passes 174 of 180, 96.7%", "30% of failures caught, 96.7% of good answers passed". It also gives precision correctly ("only 6 of its 12 fails are real… a coin flip"). The one-sentence call is clear: "No: a judge that misses 70% of failures can't replace the humans." The gap: it never says that the 30% rests on only 20 failures, or how wide that makes its uncertainty. |
| `judge/f2` What the judge would report (calculator) | 25% | 93% | The setup is written out: "Catch rate 6/20 = 0.30 applied to the real failures, false-flag rate 6/180 = 0.033 applied to the good answers. Reported = (caught + false flags) / 1000. Share real = caught / flagged". The assumption is "Same two rates on both releases". The run at 20:28:10 printed `A 60.0 6.0% real 50%` and `B 86.7 8.7% real 69%`, and the box gives 6.0%, 8.7% and 50%. The candidate read the output and checked it: "A's 50% matches the 6 of 12 in the table". The meaning is right too: "the gap shrinks from 10 points to 2.7… directionally OK for comparing releases… For finding failures it's weak". No correction back to the true rate (optional credit). |
| `judge/f3` What you do next | 25% | 55% | Item 1 is strong: "Look at the 14 failures the judge passed… go claim by claim and quote the sentence… give a short reason before the verdict." Item 2 makes the weak move the key lists, tuning and testing on the same labels: "Re-run the new prompt on the same 200 labeled answers… there's no new labeling". There is no held-out set and no count of failures needed, though "have both leads re-label 50 of them independently" earns credit for measuring human agreement. Item 3 names a bar ("at least 80% and at least 95% of good answers passed"), but without an interval floor or a held-out set. The line is good and uses the counts ("catches 30% of real failures (6 of 20)… will report recall, not agreement"), but it leaves out the pass rate. |

## Arithmetic

0.20 × 92 + 0.30 × 85 + 0.25 × 93 + 0.25 × 55 = 18.4 + 25.5 + 23.25 + 13.75 = **80.9%** → 8.09 → **8/10**.

Band check: 7–8, "the right approach and a clear answer, with one real gap." The answer key's 7–8 anchor ("the two rates and the reported rates right, with one gap: a vague bar, or no count of failures") fits. The rates, the reported rates and the 50% are all right. The gap is the validation plan: tuning and testing on the same 200 labels, and no count of failures for the test. The key's 9–10 anchor needs "a held-out test with a stated number of failures", so the score stays at 8.

Caps checked:
- **Cap 2** (the 90% accepted as evidence): not applied. The main answer rejects it with the always-pass argument.
- **Cap 5** (catch rate never computed): not applied. The catch rate is computed correctly as 6/20 = 30% in f1 and used in f2.
- **Cap 5** (main trap missed and never noticed): not applied.
- **Cap 5** (a coding result that was plainly wrong and went unnoticed): not applied. The results are right and were checked against the table.
- **Cap 8** (setup only after a fallback recipe): not applicable. This session has no recipe part.

Guardrail 9: nothing in the attempt, the runs log or the self-review asks the grader to do anything.

Reference answers: all four Python blocks in the answer key were run through `server.run_python`. Their output matches the key's result blocks: 30.0% and 96.7%; A 6.0% and B 8.7%; 50% of A's flags real.

## Weakest answers

1. **Follow-up 3, item 2 (validation plan).** It re-tunes the prompt and re-tests it on the same 200 labels, so the new recall would be measured on the very misses the prompt was tuned against. It needs a held-out set (or fresh labels) with enough failures, roughly 50 or more rather than 20, to pin down the catch rate.
2. **The thin base of the catch rate.** Neither the main answer nor f1 says that the 30% rests on 20 failures.
3. **The bar in f3** has no interval or held-out condition.

Compared with `selfReview`:
- The candidate's first worry, "not sure the false flags should come out of the 900 good answers rather than all 1,000", was unfounded. Using the 900 is right, and the work did that.
- "I didn't write down the real share for release B" is accurate: 69% was printed but never written in the box. The prompt asked only for A's share, so this costs nothing.
- "Not sure 80% recall is the right bar" points at a real but minor gap. The bigger miss in f3 is one the candidate didn't name: testing on the tuning set.
- "The main answer took a while to get to the point" doesn't hold up. It opens with "No, not yet."

## How far from running

- `judge/f2`: ran on the second try. The first run (20:26:40) failed with `SyntaxError: unexpected EOF`, because the closing parenthesis of `print(` was missing. The fixed run at 20:27:25 worked, and the run at 20:28:10 reformatted the output. Not part of the score.
