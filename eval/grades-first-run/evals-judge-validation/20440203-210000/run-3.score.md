# Score: LLM-judge validation

Attempt `20440203-210000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Leads with "Not on agreement alone" and gives the always-pass argument ("a judge that passed everything would still agree about 90% of the time without catching a single bad answer"), with an assumption ("maybe 10% of answers"). Asks for "the confusion matrix ... precision and recall on the fail class ... and how many failures there are in the labeled sample". Missing: how well the two humans agree with each other, and whether the labeled sample looks like production; no explicit question written. |
| `judge/f1` The table behind the 90% | 30% | 40% | "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures": 6 ÷ 12 is precision, not the share of real failures caught (the denominator should be the 20 human fails). "Of the 180 good answers it passed 174, 96.7%" is right. The noise caveat is attached to the wrong base ("only 12 flagged answers", not 20 failures). The call "No" is right, but rests on the wrong number ("catching only half"). |
| `judge/f2` What the judge would report | 25% | 65% | The setup is right in shape and written first: "flagged = 0.5 x real failures + 0.033 x good answers ... Real share of flags = caught / flagged", with false flags correctly applied to the good answers only and a stated assumption ("Both rates carry over"). But it carries forward the 50% catch rate from follow-up 1, so the numbers it reports, "8.0% against a true 10%", "12.7% against 20%" and "62.5% of its flags are real", are not the key's. The reading is right: under-reports, squeezes the gap ("a 10-point gap shows up as 4.7 points"), ranks the releases correctly, and "can't be the only filter". |
| `judge/f3` What you do next | 25% | 80% | First look at "the 20 answers where the judge and the humans disagreed, in both directions", with a concrete prompt change (claim by claim, reasoning before verdict, disagreements as examples). Tuning on the 200 and a fresh held-out set "that isn't touched while tuning", sized by failures: "around 50, which at a 10% failure rate is about 500 answers", with both leads double-labeling 100 to measure their agreement. A named bar ("precision and recall on failures both at least 80%, and at least 95% of good answers passed"), but no interval floor. The one-line message repeats the wrong figure ("only catches half of real failures"). |

**Arithmetic.** 0.20 × 80 + 0.30 × 40 + 0.25 × 65 + 0.25 × 80 = 16 + 12 + 16.25 + 20 = 64.25%, which rounds to 6/10.
That sits in the 5–6 band, and the key's anchor for 5–6 names this exact error ("computes the wrong thing
(precision as the catch rate)"), so no band move.

**Caps checked.**
- "The 90% accepted" (cap 2): not applied. It is rejected in the first sentence of the main answer.
- "The catch rate never computed, precision reported in its place, and the candidate doesn't notice" (cap 5):
  **applied.** The 30% (6 of 20) never appears anywhere in the attempt. "Catches 50% of failures" is 6 ÷ 12, the
  precision; it is carried into follow-up 2 (`catch = 6 / 12`) and the line to the team, and nothing in the attempt
  or the self-review questions it. Final score 5/10.
- SCORING.md cap 8 (setup after a fallback): not applicable, the session has no recipe part.
- SCORING.md cap 5 (main trap missed): the main trap (agreement inflated by rare failures) was caught, so this cap
  does not apply on its own; the key's catch-rate cap above is what binds.
- No text in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Follow-up 1, the catch rate.** 6 ÷ 12 = 50% is "of what it flagged, how much was really bad". The share of real
   failures it catches uses the column total, 20 human fails, as the denominator. The caveat about noise also points
   at the wrong base: the thin number is the 20 failures.
2. **Follow-up 2, the numbers.** The setup is right, but every number inherits the 50%, so the reported rates and the
   real share of flags are off; a check of the "caught" count against follow-up 1's table (6 caught of 20) would have
   shown it.
3. **Follow-up 3, the message.** The line sent to the team repeats "catches half", so the wrong number would travel.

The candidate's own note lists follow-up 3's label count ("not sure 500 new labels is a realistic ask"), follow-up
2's code errors and the main answer's lead. None of the three is the real weakness: the label plan is one of the
strongest parts, the code errors don't count toward the score, and the main answer already leads with the call. The
catch-rate mix-up in follow-up 1 is not mentioned.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 4 | ran (21:17:20) | a misspelled variable (`god` for `good`) at 21:08:05, fixed at 21:08:35; a missing `}` in an f-string at 21:16:45, fixed at 21:17:20 |

## Time

18:15 of 19:00 (1,475 seconds from start to finish, less a 6:20 pause during follow-up 2). The main answer took 2:30,
follow-up 1 4:40, follow-up 2 about 6:20 of working time and follow-up 3 about 4:45.
