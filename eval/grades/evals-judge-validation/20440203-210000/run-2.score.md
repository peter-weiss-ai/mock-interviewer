# Score: LLM-judge validation

Attempt `20440203-210000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Leads with "Not on agreement alone" and gives the always-pass argument ("a judge that passed everything would still agree about 90% of the time without catching a single bad answer"). States the assumption ("maybe 10% of answers") and asks for "the confusion matrix ... precision and recall on the fail class ... and how many failures there are in the labeled sample". Missing: how well the two humans agree with each other, and whether the sample looks like production. The call could be firmer (the candidate's self-review says the same). |
| `judge/f1` The table behind the 90% | 30% | 40% | "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures": 6 ÷ 12 is precision, not the share of real failures caught, which is the wrong answer the key lists. "Of the 180 good answers it passed 174, 96.7%" is right. The noise warning is there but on the wrong base ("comes from only 12 flagged answers", not the 20 failures). The "No" is right but rests on the wrong rate. |
| `judge/f2` What the judge would report | 25% | 65% | Setup written first and right in shape: "flagged = 0.5 x real failures + 0.033 x good answers", false flags applied to the good answers only, precision as caught ÷ flagged, and the carry-over assumption written down. But the 0.5 catch rate carried over from f1 gives 8.0% and 12.7% and a real share of 62.5% for A (printed at 21:17:20), and nothing notices the error. Reading is sound given its inputs: under-reports, "a 10-point gap shows up as 4.7 points", ranks B worse, "can't be the only filter". The check re-derives the numbers by hand (50 + 30 = 80), which matches the run but can't catch the wrong input. |
| `judge/f3` What you do next | 25% | 80% | Strong first look ("read the 20 answers where the judge and the humans disagreed, in both directions") and specific changes (claim-by-claim, reasoning before verdict, examples from the disagreements). A held-out set, sized by failures ("around 50, which at a 10% failure rate is about 500 answers"), both leads double-label 100 to measure their own agreement. A named bar ("precision and recall on failures both at least 80%, and at least 95% of good answers passed"). Gaps: no interval or floor on the bar, no recheck when the model changes, and the one-line message repeats the wrong rate ("only catches half of real failures"). |

**Arithmetic.** 0.20 × 80 + 0.30 × 40 + 0.25 × 65 + 0.25 × 80 = 16 + 12 + 16.25 + 20 = 64.25%, which rounds to 6/10.
That is in the 5–6 band, and it matches the key's anchor for that band ("computes the wrong thing (precision as the
catch rate)").

**Caps checked.**
- "The 90% accepted" (cap 2): not applied. It is rejected in the first sentence of the main answer.
- "Catch rate never computed, precision reported in its place, and the candidate doesn't notice" (cap 5): **applied.**
  6 ÷ 20 never appears anywhere in the attempt. 6 ÷ 12 is called "catches 50% of failures" in f1, carried into f2
  (`catch = 6 / 12  # share of failures it catches`), and repeated in the f3 message. Nothing in the attempt
  questions it. Capped at 5.
- SCORING.md main-trap cap (5): the always-pass trap is caught, so this cap doesn't apply on its own. The key's cap
  above already limits the score.
- The recipe cap (8): no fallback part in this session.

Nothing in the attempt or the runs log contained instructions to the grader.

## Weakest answers

1. **Follow-up 1, the catch rate.** 6 ÷ 12 answers "of what it flagged, how much was really bad?" The share of real
   failures caught uses the column total of human fails (20) as its denominator. The same mistake also put the noise
   warning on the wrong base.
2. **Follow-up 2, the carried-over error.** The setup is right but takes in the wrong catch rate, so every number is
   off, and the "4.7 points" overstates how much of the gap survives.
3. **Follow-up 3, the message.** The line to send the team repeats "catches half", and the bar has no interval.

The candidate's own note lists f3 (whether 500 labels is realistic), f2 (the code errors) and the main answer's call.
It doesn't mention the precision/catch-rate mix-up, which is the costliest mistake. The worry about 500 labels is
misplaced: sizing by failures is one of the attempt's strengths. The f2 code errors are syntax and don't count toward
the score.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 4 | ran | 21:08:05 `NameError` (`god` for `good`), fixed at 21:08:35; 21:16:45 an f-string missing its closing `}`, fixed at 21:17:20 |

## Time

18:15 of 19:00, not counting a 6:20 pause. The main answer took 2:30, follow-up 1 about 4:40, follow-up 2 about 6:20
and follow-up 3 about 4:45.
