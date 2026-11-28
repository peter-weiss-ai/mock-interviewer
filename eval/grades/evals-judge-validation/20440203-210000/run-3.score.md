# Score: LLM-judge validation

Attempt `20440203-210000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Leads with "Not on agreement alone" and gives the always-pass argument ("a judge that passed everything would still agree about 90% of the time without catching a single bad answer"), with the assumption "maybe 10% of answers". Asks for "the confusion matrix ... precision and recall on the fail class ... and how many failures there are in the labeled sample". Missing: human-to-human agreement as the ceiling, and whether the labeled sample looks like production. |
| `judge/f1` The table behind the 90% | 30% | 40% | "It flagged 12 answers and only 6 of those were real failures, so it catches 50% of failures": that is precision (6/12), not the catch rate (6 of the 20 human failures). The second number is right: "of the 180 good answers it passed 174, 96.7%". The noise caveat rests on the wrong base ("comes from only 12 flagged answers"), not the 20 failures. The call "No" is right but built on the wrong number. |
| `judge/f2` What the judge would report | 25% | 65% | The setup is written and right in shape: "flagged = 0.5 x real failures + 0.033 x good answers", false flags applied to the good answers only, "Real share of flags = caught / flagged". It carries the 50% from follow-up 1, so it reports 8.0% and 12.7% and "62.5% of its flags are real" (the key's figures come from 30%). The reading is right in kind: under-reports, compresses the gap ("a 10-point gap shows up as 4.7 points"), still ranks B worse, "can't be the only filter". |
| `judge/f3` What you do next | 25% | 75% | Reads "the 20 answers where the judge and the humans disagreed, in both directions", then a specific change (claim by claim, reasoning before verdict, disagreements as examples). Holds out a new set "that isn't touched while tuning" sized by failures ("around 50, which at a 10% failure rate is about 500 answers"), both leads double-label 100 to measure their agreement. A named bar (recall ≥ 80%, ≥ 95% of good answers passed). Gaps: no intervals on the test-set rates, and the line to send repeats the wrong figure ("only catches half of real failures"). |

**Arithmetic.** 0.20 × 80 + 0.30 × 40 + 0.25 × 65 + 0.25 × 75 = 16 + 12 + 16.25 + 18.75 = 63.0%, which rounds to 6/10.
That is in the 5–6 band, and matches the key's 5–6 anchor ("sees that agreement misleads, but computes the wrong
thing (precision as the catch rate)").

**Caps checked.**
- *Capped at 2, the 90% accepted:* not applied. It is rejected in the first sentence of the main answer.
- *Capped at 5, the catch rate never computed because precision is reported in its place, and the candidate doesn't
  notice:* **applied.** Follow-up 1 reports 6/12 = 50% as "catches 50% of failures"; follow-up 2 uses `catch = 6 / 12`
  with the comment "share of failures it catches"; follow-up 3's line to the team repeats "only catches half". 6 of
  the 20 human failures is never computed, and nothing in the attempt or the self-review questions the 50%.
- *SCORING.md cap of 5, a result the candidate could have seen was wrong:* not separately applicable; covered by the
  key's cap above.
- *Cap of 8, setup after a fallback:* not applicable, no fallback part in this session.

Final: 6 capped to **5/10**.

Nothing in the attempt or runs log contains instructions to the grader.

## Weakest answers

1. **Follow-up 1, the catch rate.** 6 ÷ 12 answers "of what it flagged, how much was really bad?". The share of real
   failures it catches uses the column total (20 humans said fail) as the denominator. This one slip carries into
   every later part.
2. **Follow-up 2, the inputs.** The setup is right, but with the wrong catch rate the reported rates and the real share
   of flags are all off.
3. **Follow-up 3, the line to send.** Repeats "half of real failures", and the bar has no interval or floor.

The candidate's self-review names follow-up 3's label count ("not sure 500 new labels is a realistic ask"), the code
errors in follow-up 2, and the lead of the main answer. None of the three is the real weakness: the 500 labels are
sized correctly by failures, the code errors don't affect the score, and the main answer does lead with the call. The
precision-for-catch-rate mix-up is not mentioned.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 4 | ran | a misspelled variable (`god`, 21:08:05), fixed at 21:08:35; an unclosed f-string brace (21:16:45), fixed at 21:17:20 |

## Time

18:14 on the question, inside the 19 minutes (one pause of 6:20 not counted). The main answer took 2:30,
follow-up 1 about 4:40, follow-up 2 about 6:20 of clock time (excluding the pause), follow-up 3 about 4:45.
