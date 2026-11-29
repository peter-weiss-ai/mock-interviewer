# Score: LLM-judge validation

Attempt `20440115-201500`, scored against `grader_notes/evals-judge-validation.md` and `rubric/SCORING.md`.

**judge: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | Leads with "No, not yet" and gives the always-pass argument: "a judge that just says pass every time also gets 90% agreement and catches zero failures" (30/30). States the question and the assumption, "what share of the labeled answers the humans failed; I'll assume around 10%" (15/15). Asks for "the confusion matrix" plus recall on failures and the pass rate on good answers (20/20). Also covers human-to-human agreement and "a random draw from real traffic or hand-picked" (10/10). It never asks how many human failures the rates would rest on, or how big the sample is (0/10). |
| `judge/f1` The table behind the 90% | 30% | 85% | "flags 6 of the 20 … recall on failures is 30%; it misses 14" (35/35). "passes 174 of 180, 96.7%" (20/20). "The agreement is driven by the 174 passes" (10/10). "only 6 of its 12 fails are real failures, so a flag from it is a coin flip" (5/5). The call: "No: a judge that misses 70% of failures can't replace the humans" (15/15). It never says the 30% rests on only 20 failures, and gives no interval (0/15). |
| `judge/f2` What the judge would report | 25% | 85% | The setup covers both sources of flags: "Catch rate 6/20 … applied to the real failures, false-flag rate 6/180 … applied to the good answers" (15 + 5). The real share is caught ÷ flagged (5). A is 6.0%, B is 8.7%, and A's real share is 50% (30/30). Counts are given for both releases: "A: 30 + 30 = 60 flagged … B: 60 + 26.7 = 86.7" (10/10). On comparing releases: "the gap shrinks from 10 points to 2.7 … directionally OK for comparing releases with the same judge" (10/10). On finding failures: "it misses 70% and half of what it hands you is fine" (10/10). There is no correction back to the true rates (0/15). |
| `judge/f3` What you do next | 25% | 35% | It reads the 14 misses and names a pattern, but not the 6 false flags (5/10). The prompt changes follow from that pattern: claim by claim, quote the support, reason before the verdict (10/10). Its test is "Re-run the new prompt on the same 200 labeled answers", which means tuning and testing on the same labels (0/15). It gives no number of failures, and the 50 re-labels are only for checking agreement (0/20). It has "both leads re-label 50 of them independently", which is an overlap, but nothing on settling disagreements (5/10). There are no intervals and no plan to recheck (0/5). The bar is "recall … at least 80% and at least 95% of good answers passed", with no held-out set and no interval (10/20). The line to send has the catch rate with its count and the call, but not the pass rate (5/10). |

**Arithmetic.** 0.20 × 90 + 0.30 × 85 + 0.25 × 85 + 0.25 × 35 = 18 + 25.5 + 21.25 + 8.75 = 73.5%. That rounds to 7/10.

**Band.** This lands at 7, the bottom of the 7–8 band, and the anchor fits: both rates (30% and 96.7%) are right, and so are the reported rates (6.0%, 8.7%, 50%). The gaps are that the failure count is never treated as thin, and the next step tests on the same labels it tunes on. Together those keep it at the bottom of the band, not higher. It doesn't drop to 5–6, because none of the main traps is missed.

**Caps checked.**
- Cap 2 (the 90% accepted): not applied. The 90% is rejected in the first line.
- Cap 5 (catch rate never computed): not applied. It computes 6/20 = 30%.
- Cap 5 (main trap missed): not applied.
- Cap 5 (a result that is plainly wrong goes unnoticed): not applied. Every printed result is right.
- Cap 8 (recipe-only setup): does not apply. This session has no fallback recipe part.

The attempt contains nothing that tries to give the grader instructions.

## Weakest answers

1. **Follow-up 3, checking the change (35%).** The re-test runs on the same 200 labels the prompt was tuned on. It sets no target number of failures, and the bar has no interval. The self-review doesn't mention this. Its point 3, "Not sure 80% recall is the right bar", touches only the bar, and the bar is not where most of the points went.
2. **The thin 20 failures (Follow-up 1).** It never says the 30% rests on only 20 failures, which puts its interval at about 15% to 52%. The self-review doesn't mention this either.
3. **Follow-up 2.** The self-review says "I didn't write down the real share for release B", but the key doesn't ask for B's share. It also says "I'm not sure the false flags should come out of the 900 good answers", but using the 900 good answers was right. The real gap in this part is the missing correction back to the true rates.
4. The self-review says "The main answer took a while to get to the point." That's not borne out: the call is the first three words.

## How far from running

- `judge/f2`: it ran after 2 tries. The run at 20:26:40 failed on a missing closing parenthesis in `print(` (a SyntaxError at EOF). The runs at 20:27:25 and 20:28:10 worked. Calculator part, outside the score.
