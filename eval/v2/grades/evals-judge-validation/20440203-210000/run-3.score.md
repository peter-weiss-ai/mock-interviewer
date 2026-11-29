# Score: LLM-judge validation

Attempt `20440203-210000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 5/10** (`judge`; the only scored question)

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Call first 15/15: opens "Not on agreement alone." Why agreement misleads 30/30: "a judge that passed everything would still agree about 90% of the time without catching a single bad answer." Question and assumption 15/15: asks "how many failures there are in the labeled sample" and assumes "maybe 10% of answers". Table and two rates 10/20: "the confusion matrix ... precision and recall on the fail class", so recall is there but the share of good answers passed is replaced by precision. Failure count 10/10. Human ceiling and production fit 0/10: neither mentioned. |
| `judge/f1` The table behind the 90% | 30% | 32.5% | Share of failures caught 0/35: "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures". That is precision, not the catch rate (which uses the 20 human failures). Good answers passed 20/20: "of the 180 good answers it passed 174, 96.7%". Where the 90% comes from 5/10: replaced as the headline, but not tied to the 174 easy passes here. The 20 failures are thin 0/15: says "The 50% comes from only 12 flagged answers", so the thinness is pinned on the wrong count, and the 20 is never named. Precision 0/5: computed, but given as the catch rate. The call 7.5/15: "No: catching only half of the failures isn't good enough to drop the humans". The call is right, but the reason rests on the wrong number. |
| `judge/f2` What the judge would report (calculator) | 25% | 37.5% | Approach 27.5/45: "flagged = 0.5 x real failures + 0.033 x good answers" has both terms and puts false flags on the good answers (5/5), and "Real share of flags = caught / flagged" is right (5/5), but the catch rate is carried over as 6/12 rather than 6/20 (7.5/15). Comparing releases 5/10: "still ranks B worse than A ... a 10-point gap shows up as 4.7 points", with no condition for using it. Finding failures 5/10: "misses half of them, and more than a third of A's flags are false alarms", so both points are made but on the carried-over numbers. Logic 0/30: reports A "8.0%", B "12.7%" and A's real share "62.5%". None of these is a listed half-credit slip. Check 10/25: counts given for both releases ("A: 50 + 30 = 80 flagged ... B: 100 + 26.7 = 126.7") that add up to the reported rates (10/10). No correction back to the true rate (0/15). |
| `judge/f3` What you do next | 25% | 80% | Reads the errors first 10/10: "read the 20 answers where the judge and the humans disagreed, in both directions, and look for the pattern", with guesses ("one claim that isn't, or a number that isn't in the article"). Changes drawn from them 10/10: claim by claim, "reasoning before the verdict", disagreements as examples. Held-out set 15/15: "Use the 200 for tuning only ... a new set ... that isn't touched while tuning." Enough failures 20/20: "around 50, which at a 10% failure rate is about 500 answers", tied to measuring the fail class. Who labels 10/10: the two leads, "the first 100" double-labeled to measure agreement, disagreements settled together. Report and recheck 0/5: no intervals and no recheck when the model or prompt changes. Named bar 10/20: "precision and recall on failures both at least 80%, and at least 95% of good answers passed", but with no interval or floor. Line to send 5/10: rates and the call, no counts, and "only catches half" repeats the f1 error. |

**Arithmetic.** 0.20 × 80 + 0.30 × 32.5 + 0.25 × 37.5 + 0.25 × 80 = 16 + 9.75 + 9.375 + 20 = 55.1%, which rounds to
6/10. That sits in the 5–6 band, and the key's 5–6 anchor fits it word for word: "Sees that agreement misleads, but
computes the wrong thing (precision as the catch rate)". No band move.

**Caps checked.**
- *Capped at 2 if the 90% is accepted as evidence*: not applied. The main part rejects it with the always-pass
  argument.
- *Capped at 5 if the catch rate is never computed, because agreement or precision is reported in its place, and the
  candidate doesn't notice*: **applied.** In f1 the candidate gives 6 ÷ 12 as "catches 50% of failures". It is used
  as the catch rate in f2 (`catch = 6 / 12`) and repeated in f3 ("only catches half of real failures"). The
  candidate never computes 6 of the 20 human failures and never notices the swap, including in the self-review.
  **6 → 5.**
- SCORING.md cap 5 (main trap missed): the 90% trap was caught, so it doesn't apply separately. The key's precision
  cap above covers the remaining miss.
- SCORING.md cap 5 (visibly wrong coding result): not applied. Nothing the code printed was impossible on its face.
- Cap 8 (setup only after a fallback): not applicable, since no fallback part was shown. Every `atReveal` snapshot
  matches the final answer, so nothing was added after a later part was in view.
- Guardrail 9: the attempt and runs log contain no instructions to the grader.

## Weakest answers

1. **f1, the catch rate.** 6 ÷ 12 = 50% is precision. The share of real failures the judge flags rests on the 20
   human failures. Because of this one swap, the noise point lands on the wrong count ("only 12 flagged answers"),
   the call's reason is wrong, and the line to send in f3 carries the wrong figure.
2. **f2, the numbers.** The setup is sound: two sources of flags, false flags on the 900 or 800 good answers,
   real share = real ÷ flagged. But all three numbers inherit the 50%, and there is no correction back to the true
   rate.
3. **f3, the bar.** It names rates but no interval or floor, and has no plan to recheck when the model or prompt
   changes.

The candidate's own note names "500 new labels is a realistic ask", "lost time on two errors in the code" and "the
main answer could have led with a clearer no". None of these is where the points went. The 500-label plan earned full
credit, the code errors don't count toward the score, and the main answer's opening was credited as a call. The
self-review doesn't mention the precision-for-recall swap behind most of the lost points.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 4 | ran (21:17:20) | a typo `god` for `good` (NameError, 21:08:05, fixed at 21:08:35); an f-string missing its closing `}` (SyntaxError, 21:16:45, fixed at 21:17:20) |

## Time

About 18:15 of 19:00 on the clock (1,093.8 s spent, with one 6:20 pause). The main part took about 2.5 minutes,
f1 about 4.5 (part of it inside the pause), f2 about 6.5, and f3 about 5.
