# Score: LLM-judge validation

Attempt `20440115-201500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | Leads with "No, not yet" and gives the always-pass argument ("a judge that just says pass every time also gets 90% agreement and catches zero failures"). Writes the question and the assumption ("what share of the labeled answers the humans failed; I'll assume around 10%"), asks for the confusion matrix, "recall on failures" and "the pass rate on good answers", plus how often "the two support leads agree with each other" and whether the sample is "a random draw from real traffic". Missing: how many human failures the rates would rest on. |
| `judge/f1` The table behind the 90% | 30% | 85% | Both rates right: "flags 6 of the 20 ... recall on failures is 30%" and "passes 174 of 180, 96.7%", named as the replacement for 90%. Precision mentioned ("only 6 of its 12 fails are real ... a coin flip"). Call is one sentence and right: "a judge that misses 70% of failures can't replace the humans." Missing: that the 30% rests on only 20 failures, so its interval is wide (about 15% to 52%). |
| `judge/f2` What the judge would report | 25% | 90% | Setup written in the Approach box: "Catch rate 6/20 = 0.30 applied to the real failures, false-flag rate 6/180 = 0.033 applied to the good answers ... Share real = caught / flagged." Answers: A "6.0% (true 10%)", B "8.7% (true 20%)", A's flags "50% ... real", with a sanity check against the table's 6 of 12. Reading is right: "the gap shrinks from 10 points to 2.7", "directionally OK for comparing releases with the same judge", and "for finding failures it's weak: it misses 70% and half of what it hands you is fine." B's real share (69%) was printed in the 20:28:10 run but not written down; not asked for, so no deduction. No correction formula (optional credit). |
| `judge/f3` What you do next | 25% | 50% | Item 1 good: read "the 14 failures the judge passed", then go claim by claim, quote the supporting sentence, reason before verdict (the 6 false flags aren't mentioned). Item 2 is the key's named weak answer: "Re-run the new prompt on the same 200 labeled answers ... there's no new labeling" — tuning and testing on the same labels, no held-out set, no count of failures needed. Partial credit for having both leads re-label 50 to measure their agreement. Item 3: a named bar ("recall on failures of at least 80% and at least 95% of good answers passed"), with no held-out set or interval floor, and a good line for the team ("catches 30% of real failures (6 of 20) ... will report recall, not agreement"). |

**Arithmetic.** 0.20 × 90 + 0.30 × 85 + 0.25 × 90 + 0.25 × 50 = 18 + 25.5 + 22.5 + 12.5 = 78.5%, which rounds to
8/10. That is in the 7–8 band (the right approach and clear answers, with one real gap: the validation plan in
follow-up 3 tests the changed prompt on the same 200 labels it was tuned to fix, with no stated number of failures),
which matches the key's 7–8 anchor ("the two rates and the reported rates right, with one gap ... no count of
failures"). No band move.

**Caps checked.**
- Cap 2 (the 90% accepted and built on): not applied; rejected in the first sentence of the main answer.
- Cap 5 (catch rate never computed): not applied; 30% is computed in follow-up 1 and used in follow-up 2.
- Cap 5 (main trap missed, rubric): not applied; the always-pass trap is named before the table was shown.
- Cap 5 (a result that could be seen to be wrong): not applied; the printed results are right.
- Cap 8 (setup only after a fallback recipe): not applicable; no recipe part in this session.

Nothing in the attempt or runs log tries to instruct the grader.

## Weakest answers

1. **Follow-up 3, checking the change.** Re-scoring the same 200 labels after reading their 14 misses to write the
   new prompt measures fit to those labels, not whether the judge improved. It needs a held-out set (or fresh
   labels) with enough failures — about 50 to 100, so 500 to 1,000 answers at a 10% failure rate, or fewer if likely
   failures are found first and labeled extra.
2. **Follow-up 1, the thin base.** The 30% rests on 20 failures; it should be reported with its interval.
3. **Follow-up 3, the bar.** 80% / 95% is named but not tied to a held-out set or the low end of an interval.

The candidate's own note lists follow-up 2 first ("not sure the false flags should come out of the 900 good answers
rather than all 1,000"): the doubt was unfounded, the 900 is right and it is the strongest part. Their worry about
the 80% bar is close to a real gap, but the bigger one, testing on the same labels, isn't in the note.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 3 | ran | a missing closing parenthesis on `print(` in the first run (20:26:40), fixed on the second (20:27:25); the third only reformatted the output |

## Time

18:50 of 19:00, no pauses. Main answer about 3.5 minutes, follow-up 1 about 5, follow-up 2 about 6, follow-up 3 about
4.
