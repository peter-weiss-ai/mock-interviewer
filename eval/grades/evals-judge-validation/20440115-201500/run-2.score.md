# Score: LLM-judge validation

Attempt `20440115-201500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 8/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 90% | Leads with "No, not yet" and gives the always-pass argument ("a judge that just says pass every time also gets 90% agreement and catches zero failures"). Writes the question and the assumption ("what share of the labeled answers the humans failed; I'll assume around 10%"), and asks for the confusion matrix, "recall on failures" and "the pass rate on good answers". Also asks "how often the two support leads agree with each other" and whether the sample is "a random draw from real traffic or hand-picked". Missing: how many human failures those two rates would rest on. |
| `judge/f1` The table behind the 90% | 30% | 85% | Both rates right and with the right denominators: "flags 6 of the 20 answers the humans failed, so recall on failures is 30%" and "passes 174 of 180, 96.7%", reported "in place of 90%". Precision noted ("only 6 of its 12 fails are real failures, so a flag from it is a coin flip"). The call is right: "a judge that misses 70% of failures can't replace the humans." Missing: that the 30% rests on only 20 failures, so its interval is wide (about 15% to 52%). |
| `judge/f2` What the judge would report | 25% | 92% | The setup is written above the code and is right: "Catch rate 6/20 = 0.30 applied to the real failures, false-flag rate 6/180 = 0.033 applied to the good answers. Reported = (caught + false flags) / 1000. Share real = caught / flagged." Assumption written ("Same two rates on both releases"). Numbers: "A: 30 + 30 = 60 flagged, 6.0%", "B: 60 + 26.7 = 86.7 flagged, 8.7%", "50% of the flags are real"; the 20:28:10 run printed them, and B's real share ("real 69%"). A check that was traced: "A's 50% matches the 6 of 12 in the table". The reading is right: "the gap shrinks from 10 points to 2.7", "directionally OK for comparing releases with the same judge", and "for finding failures it's weak: it misses 70% and half of what it hands you is fine." Not mentioned: correcting the reported rate back, or reading the gap against the judge's noise. |
| `judge/f3` What you do next | 25% | 55% | Item 1 is strong: read "the 14 failures the judge passed", a likely pattern ("mostly supported with one claim that isn't"), and specific changes (claim by claim, quote the supporting sentence, reason before the verdict). Item 2 is the answer key's weak case: "Re-run the new prompt on the same 200 labeled answers", the labels the prompt is tuned on, so there is no held-out set, and no number of failures (still 20). Credit for "have both leads re-label 50 of them independently" to measure human agreement. Item 3: a named bar ("recall on failures of at least 80% and at least 95% of good answers passed"), with no held-out set or interval floor, and a good one-line message ("only catches 30% of real failures (6 of 20), so it can't replace hand-labeling yet"). |

**Arithmetic.** 0.20 × 90 + 0.30 × 85 + 0.25 × 92 + 0.25 × 55 = 18 + 25.5 + 23 + 13.75 = 80.25%, which rounds to
8/10. That is in the 7–8 band and fits the anchors: both rates and the reported rates are right, and there is one
real gap, the plan to check the fix on the same labels it was tuned on, with no count of failures. The 9–10 anchor
calls for a held-out test with a stated number of failures, which is not there, so the score stays at 8.

**Caps checked.**
- *Capped at 2 if the 90% is accepted:* not applied. It is rejected in the first sentence with the always-pass argument.
- *Capped at 5 if the catch rate is never computed:* not applied. 6/20 = 30% is in follow-up 1 and reused in follow-up 2.
- *Capped at 5 for missing the main trap:* not applied, for the same reason.
- *Capped at 5 for a result the candidate could have seen was wrong:* not applied. The printed numbers are right.
- *Capped at 8 for setup after a fallback part:* not applied. There is no fallback recipe in this session.

Nothing in the attempt or the runs log asks the grader to do anything.

## Weakest answers

1. **Follow-up 3, checking the fix.** Re-running the tuned prompt on "the same 200 labeled answers" grades it on the
   labels it was fitted to, and those hold only 20 failures. A held-out (better, fresh) set with a stated number of
   failures is the missing piece.
2. **Follow-up 1, the size of the base.** The 30% comes from 20 failures, and that is not said.
3. **Main answer.** Strong, but it never asks how many failures the labeled set holds.

The candidate's own note lists different things. (1) "I didn't write down the real share for release B": that is
true of the Think out loud box, but the 20:28:10 run printed "real 69%", and the question only asked for A's share.
The worry "the false flags should come out of the 900 good answers rather than all 1,000" was unfounded: 900 is
right. (2) "The main answer took a while to get to the point": it leads with "No, not yet", so this is not a weakness.
(3) "Not sure 80% recall is the right bar": 80% is a reasonable named bar. The real gap in follow-up 3 is item 2,
which the note does not mention.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 3 | ran | a missing closing parenthesis on `print(` in the first run (20:26:40, SyntaxError), fixed at 20:27:25; the third run (20:28:10) only changed the formatting |

## Time

18:50 of 19:00, with no pause and no overtime. The main answer took about 3.5 minutes, follow-up 1 about 5, follow-up 2
about 6 and follow-up 3 about 4.
