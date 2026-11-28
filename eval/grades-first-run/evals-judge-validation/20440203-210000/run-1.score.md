# Score: LLM-judge validation

Attempt `20440203-210000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Opens with "Not on agreement alone" and gives the always-pass argument: "a judge that passed everything would still agree about 90% of the time without catching a single bad answer". States the assumption ("Failures are probably rare, maybe 10%"), asks for "the confusion matrix", "precision and recall on the fail class" and "how many failures there are in the labeled sample". Missing: how well the two humans agree with each other, and whether the labeled sample looks like production. The call could be firmer (the candidate's self-review says the same). |
| `judge/f1` The table behind the 90% | 30% | 40% | "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures": 6 ÷ 12 is precision, not the catch rate (that is 6 of the 20 human failures). "Of the 180 good answers it passed 174, 96.7%" is right. The noise remark points at the wrong base ("only 12 flagged answers", not the 20 failures). The "No" is right, but it rests on the wrong number ("catching only half of the failures"). |
| `judge/f2` What the judge would report | 25% | 65% | The setup is written first and has the right shape: "flagged = 0.5 x real failures + 0.033 x good answers", reported rate = flagged ÷ 1,000, real share = caught ÷ flagged, with false flags applied to the good answers only and the assumption that both rates carry over. But the 0.5 is the precision from follow-up 1, so the numbers are 8.0% and 12.7% and a real share of 62.5% (the key: 6.0%, 8.7%, 50%). The reading is sound for its inputs: "it under-reports, and more so the worse the release is: a 10-point gap shows up as 4.7 points", it "still ranks B worse than A", and it "can't be the only filter". No correction back to the true rate. |
| `judge/f3` What you do next | 25% | 80% | Strong plan: "read the 20 answers where the judge and the humans disagreed, in both directions", claim-by-claim checking, "reasoning before the verdict", disagreements as examples. Tuning on the 200 only and a fresh set "that isn't touched while tuning", sized by failures ("around 50, which at a 10% failure rate is about 500 answers"), "Both leads label the first 100 of those so I know how well they agree with each other". A named bar ("precision and recall on failures both at least 80%, and at least 95% of good answers passed"), though with no interval or floor on it. The one-line message carries the wrong number forward: "The judge only catches half of real failures". |

**Arithmetic.** 0.20 × 80 + 0.30 × 40 + 0.25 × 65 + 0.25 × 80 = 16 + 12 + 16.25 + 20 = 64.25%, which rounds to 6/10.
That is in the 5–6 band, which fits the key's anchor for exactly this attempt: "Sees that agreement misleads, but
computes the wrong thing (precision as the catch rate)". No move needed.

**Caps checked.**
- "The 90% accepted" (cap 2): not applied. The 90% is rejected in the first sentence of the main answer, with the
  always-pass argument.
- "The catch rate never computed, because agreement or precision is reported in its place, and the candidate doesn't
  notice" (cap 5): **applied**. The share of real failures flagged (6 of 20) is never computed anywhere in the
  attempt. Precision (6 ÷ 12 = 50%) is called the catch rate in follow-up 1, used as the catch rate in follow-up 2
  (`catch = 6 / 12        # share of failures it catches`), and repeated in the line to the team in follow-up 3
  ("only catches half of real failures"). The candidate names "precision and recall" as two things in the main answer
  and in the bar, but never notices that the 50% is the first and not the second. 6 is capped to **5**.
- "Recipe shown before the setup" (cap 8): not applicable; this session has no fallback recipe part.
- SCORING.md cap 5 for a visibly wrong result: does not add anything; the cap is already 5.

Nothing in the attempt or the runs log asked the grader to do anything. The reference answers were not re-run for
this file (no shell was available); the candidate's own numbers were checked by hand: 0.5 × 100 + (6/180) × 900 = 80
flagged (8.0%), 0.5 × 200 + (6/180) × 800 = 126.7 (12.7%), 50 ÷ 80 = 62.5%, 100 ÷ 126.7 = 78.9%, all consistent with
the run at 21:17:20.

## Weakest answers

1. **Follow-up 1, the catch rate.** 6 ÷ 12 answers "when the judge flags something, how often is it really a
   failure?". The catch rate uses the column total of human failures (20) as the denominator. This one error carries
   through follow-up 2 and the message in follow-up 3, and it is what triggers the cap.
2. **Follow-up 2, the numbers.** The structure is right, but every number inherits the 50%, and the result is never
   cross-checked against the table (for example, that a 10% release in the table produced 12 flags out of 200, 6%,
   not 8%).
3. **The main answer, the human ceiling.** Nothing on how well the two support leads agree with each other, or on
   whether the labeled sample looks like production. (Follow-up 3 does plan to measure the leads' agreement.)

The candidate's self-review lists "not sure 500 new labels is a realistic ask", "lost time on two errors in the
code" and "the main answer could have led with a clearer no". None of these names the real weak point, the 50%. The
500 labels are well justified by the failure count, and the code errors cost nothing in the score.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 4 | ran | 21:08:05 a misspelled variable (`god` for `good`), fixed at 21:08:35; 21:16:45 a missing `}` in an f-string, fixed at 21:17:20 |

## Time

18:15 of 19:00 (one pause of 6:20, not counted). The main answer took 2:30, follow-up 1 about 4:40, follow-up 2
about 6:20 and follow-up 3 about 4:45.
