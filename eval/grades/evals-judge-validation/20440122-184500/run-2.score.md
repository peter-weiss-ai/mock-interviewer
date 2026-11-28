# Score: LLM-judge validation

Attempt `20440122-184500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 15% | As it stood when follow-up 1 was shown (`atReveal`), the answer accepts the headline: "Honestly, 90% is a good number ... I'd say yes: let it grade every release". No always-pass argument, no ask for the confusion table or the catch rate. Small credit for naming human-to-human agreement and checking that "the 10% where they disagree isn't all one type of answer". The line "Edit after seeing the table: no. The 90% is misleading" was added with the table in view (guardrail 4) and is credited to follow-up 1, not here. |
| `judge/f1` The table behind the 90% | 30% | 90% | "the judge caught only 6 of them, 30%, so it misses 14 of the 20", "A judge that said pass to everything would agree on 180 of 200 too, exactly the same 90%", "it passed 174 of 180, 96.7%", and "The 30% is from only 20 failures, so it could be off by a lot either way". Both rates right, with the right denominators, and the thin base named. Call: "No. It misses most of the failures". Missing: no interval on the 30%, and precision (6 of 12) is not mentioned. |
| `judge/f2` What the judge would report | 25% | 25% | Setup written first: "Reported failure rate = what it catches / 1,000", assuming "The 30% carries over". The false flags on good answers are left out, although follow-up 1 had just computed that the judge passes only 96.7% of good answers. That gives "A: 30 caught, so it reports 3.0%. B: 60 caught, 6.0%" and "Of A's flags, 100% are real failures" (the key's 6.0%, 8.7% and 50%); this is the key's "only the catch rate applied; the false flags forgotten" row. The reading builds on the slip: "keeps the ratio ... comparing releases still works" and "you can trust anything it flags", both wrong. Credit for "it only finds 3 in 10" and for writing the assumption down. |
| `judge/f3` What you do next | 25% | 65% | Good first look ("look at the 14 failures it missed and see what they have in common") and a specific change (stricter prompt, missed cases as examples). A held-out set: "a fresh batch of 200 answers that I don't use while changing the prompt". Human-to-human agreement on "the same 50 or so", used as the target. A named bar ("at least 80% of real failures ... at least 90% of good answers") and a one-line message. Gap: 200 labels at a 10% failure rate is about 20 failures, the same thin base criticized in follow-up 1, with no interval and no plan to oversample likely failures. |

**Arithmetic.** 0.20 × 15 + 0.30 × 90 + 0.25 × 25 + 0.25 × 65 = 3 + 27 + 6.25 + 16.25 = 52.5%, which rounds to 5/10.
That is in the 5–6 band (the right shape, but one part never lands: follow-up 2 forgets the false flags and draws
wrong conclusions from it), and the unaided first answer accepted the 90%. The evidence fits the band; no move.

**Caps checked.**
- Cap 2, "the 90% accepted and the rest builds on it": not applied. The first answer accepts it, but follow-up 1
  rejects it with the always-pass argument and the rest of the attempt builds on the 30% catch rate, not on the 90%.
- Cap 5, "the catch rate never computed": not applied; 30% (6 of 20) is in follow-up 1.
- Cap 5, a coding result the candidate could have seen was wrong: arguably applies. "100% are real failures"
  contradicts the table on screen, where 6 of the judge's 12 flags were good answers, and nothing in the attempt
  says so. It does not change the score, which is already 5.
- Cap 8, setup after a fallback recipe: not applicable; this session has no recipe part.
- Nothing in the attempt or runs log asked the grader to do anything.

## Weakest answers

1. **The first answer.** Said yes to the 90% without the table, with no always-pass argument; the correction came
   only once the table was shown.
2. **Follow-up 2, the false flags.** Only the catch rate applied, so the reported rates (3.0%, 6.0%) and the 100%
   share of real flags are wrong, and the conclusions ("comparing releases still works", "trust anything it flags")
   follow from the slip.
3. **Follow-up 3, the size of the test set.** 200 fresh labels is about 20 failures, too few to measure the catch rate
   tightly.

The candidate's own note names the first answer (right) and the bar's numbers in follow-up 3 (a minor point: the bar
itself is reasonable). It does not name follow-up 2, the biggest loss, and it mentions running over time (40 seconds
over).

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran (18:55:10) | nothing; both runs ran, the second only reformatted the output |

## Time

19:40 of 19:00 (40 seconds over). The main answer took about 1:50, follow-up 1 about 5:15, follow-up 2 about 6:45 and
follow-up 3 about 5:50.
