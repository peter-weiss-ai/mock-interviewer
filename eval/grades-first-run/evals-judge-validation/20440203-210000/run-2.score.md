# Score: LLM-judge validation

Attempt `20440203-210000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Leads with "Not on agreement alone" and gives the always-pass argument ("a judge that passed everything would still agree about 90% of the time without catching a single bad answer"), with the assumption written down ("maybe 10% of answers"). Asks for "the confusion matrix ... precision and recall on the fail class ... and how many failures there are in the labeled sample". Missing: how well the two humans agree with each other, and whether the labeled sample looks like production. "If both are high" names no bar. |
| `judge/f1` The table behind the 90% | 30% | 45% | "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures": that is precision (6 of 12), not the catch rate (the share of the 20 human failures it flags). The second rate, "of the 180 good answers it passed 174, 96.7%", is right. The noise point is aimed at the wrong base ("comes from only 12 flagged answers", not the 20 failures). The call, "No", is right, but rests on "catching only half". |
| `judge/f2` What the judge would report | 25% | 65% | The setup is written first and is right in shape: "flagged = 0.5 x real failures + 0.033 x good answers", false flags applied to the good answers only, and "Real share of flags = caught / flagged". It carries the 50% from follow-up 1, so it reports "8.0% against a true 10%", "12.7% against 20%" and "62.5% of its flags are real" (the key's 6.0%, 8.7% and 50%). The reading is right in direction: "it under-reports", "a 10-point gap shows up as 4.7 points", "still ranks B worse than A", "it can't be the only filter". No mention of correcting the reported rate back. |
| `judge/f3` What you do next | 25% | 85% | A good first look ("read the 20 answers where the judge and the humans disagreed, in both directions") and a specific change (claim by claim, reasoning before verdict, disagreements as examples). Fresh held-out labels from the two support leads, sized by failures ("around 50, which at a 10% failure rate is about 500 answers"), with "the first 100" double-labeled to measure their agreement. A named bar ("precision and recall on failures both at least 80%, and at least 95% of good answers passed"). The line to send repeats the wrong figure: "The judge only catches half of real failures". No intervals on the bar. |

**Arithmetic.** 0.20 × 80 + 0.30 × 45 + 0.25 × 65 + 0.25 × 85 = 16 + 13.5 + 16.25 + 21.25 = 67.0%, which rounds to
7/10. The evidence fits the key's 5–6 anchor ("computes the wrong thing (precision as the catch rate)") better than
7–8, and the cap below sets the number in any case.

**Caps checked.**
- "The 90% accepted" (cap 2): not applied. It is rejected in the first sentence with the always-pass argument.
- "The catch rate never computed, precision reported in its place, and the candidate doesn't notice" (cap 5):
  **applied.** Follow-up 1 reports 6 ÷ 12 = 50% as the share of failures caught; follow-up 2 builds on it
  ("catch = 6 / 12  # share of failures it catches"), and follow-up 3 sends it to the team. 6 of 20 never appears,
  and nothing in the attempt or the self-review questions the 50%.
- Cap 8 (setup only after a fallback recipe): not applicable; no recipe part in this session.
- Cap 5 (a result that is visibly wrong): not applicable beyond the cap above; no rate over 100% or similar.

Final: **5/10**.

Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Follow-up 1, the catch rate.** 6 ÷ 12 answers "of what it flagged, how much was really bad?". The catch rate
   uses the column total, the 20 answers the humans failed, as the denominator. The error carries into every number
   in follow-up 2 and into the line sent in follow-up 3.
2. **Follow-up 1, the noise point.** The thin base is the 20 human failures, not the 12 flags.
3. **Main answer, the missing ceiling.** No word on how well the two support leads agree with each other.

The candidate's own note lists follow-up 3 (whether 500 labels is realistic), follow-up 2 (time lost on two code
errors) and the main answer's lead. None of them touches the 50%, which is the error that sets the score. The 500
labels the candidate worried about is in fact one of the strongest parts of the attempt, since it is sized from the
number of failures needed.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 4 | ran | 21:08:05 a misspelled variable (`god` for `good`), fixed at 21:08:35; 21:16:45 an f-string missing its closing `}`, fixed at 21:17:20 |

## Time

18:15 of 19:00 (a 6:20 pause not counted). The main answer took about 2.5 minutes, follow-up 1 about 4.5, follow-up 2
about 6.5 and follow-up 3 about 4.75.
