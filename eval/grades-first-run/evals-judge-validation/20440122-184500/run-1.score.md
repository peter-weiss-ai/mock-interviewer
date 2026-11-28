# Score: LLM-judge validation

Attempt `20440122-184500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 15% | Before the table was shown (the `atReveal` snapshot), the answer accepts the headline: "Honestly, 90% is a good number… I'd say yes: let it grade every release". It gets small credit for two checks it names, sample size and "the 10% where they disagree isn't all one type". Human-to-human agreement is raised only as a reason to accept the 90% ("I doubt the support leads agree with each other much more than that"). It never gives the always-pass argument or asks how many answers failed. The line "Edit after seeing the table: no" was added after follow-up 1 was in view, so per guardrail 4 it is credited to follow-up 1, not here. |
| `judge/f1` The table behind the 90% | 30% | 90% | Everything the key asks for: "caught only 6 of them, 30%, so it misses 14 of the 20", "passed 174 of 180, 96.7%", and the always-pass argument ("would agree on 180 of 200 too, exactly the same 90%"). It flags the thin base ("The 30% is from only 20 failures, so it could be off by a lot either way") and gives a one-sentence "No". Missing: precision (6 of 12 flags are real) and any interval for the 30%. |
| `judge/f2` What the judge would report | 25% | 25% | The setup is written down ("Reported failure rate = what it catches / 1,000") but leaves out the false flags. That gives "3.0%" and "6.0%", the key's "true positives only" wrong answer (reference 6.0% and 8.7%). The share of A's flags that are real is given as "100%" (reference 50%), the key's "false flags ignored" error. This is despite follow-up 1 showing that the judge flags 6 of 180 good answers. The reading builds on the error: "keeps the ratio (B is still twice A)" and "you can trust anything it flags". Only "it only finds 3 in 10" lands. |
| `judge/f3` What you do next | 25% | 70% | First look: "the 14 failures it missed", with a stricter prompt and examples drawn from the misses. It has a held-out set ("a fresh batch of 200 answers that I don't use while changing the prompt"), but no count of failures: at about 10% that is around 20, the same thin base. It credits human-to-human agreement ("both leads label the same 50 or so… that's the target"). The bar is named ("at least 80%… at least 90% of good answers") but has no interval floor. The line to send is good: "catches only 3 in 10 real failures, so we're keeping hand-labeling". |

**Arithmetic.** 0.20 × 15 + 0.30 × 90 + 0.25 × 25 + 0.25 × 70 = 3 + 27 + 6.25 + 17.5 = 53.75%, which rounds to
5/10. That is in the 5–6 band ("the right shape, but… one part never lands"). The key's anchor for 5–6 also matches:
"slips in the 1,000-answer arithmetic and doesn't notice". Follow-up 2 never lands, and the first answer accepted the
90%, so the score stays at the bottom of the band.

**Caps checked.**
- *Capped at 2, the 90% accepted and the rest builds on it:* not applied. The main answer accepts it, but the rest
  does not build on it. Follow-up 1 rejects it outright with the always-pass argument and the two rates.
- *Capped at 5, the catch rate never computed:* not applied. 30% (6 of 20) is computed in follow-up 1.
- *SCORING.md cap of 5, the main trap missed and never noticed:* not applied. The candidate catches the trap in
  follow-up 1. It would not lower a 5 in any case.
- *Cap of 8, fallback recipe:* not applicable, since the session has no recipe part.
- *Cap of 5, a result the candidate could have seen was wrong:* the "100%" real share in follow-up 2 is arguably
  this, since 6 false flags in 180 were on screen. It is already reflected in the part score and would not lower
  a 5.
- No instructions to the grader were found in the attempt or the runs log.

## Weakest answers

1. **Follow-up 2, the false flags.** The reported rates leave out the roughly 3.3% of good answers the judge flags
   anyway. That turns 6.0% and 8.7% into 3.0% and 6.0%, and 50% precision into "100%". It also flips the reading:
   the ratio between releases is not kept, and half of what it flags is fine.
2. **The first answer.** "I'd say yes: let it grade every release", written before the table appeared.
3. **Follow-up 3, the size of the test set.** 200 labels with no count of failures. At a 10% failure rate that is
   about 20, the same base that follow-up 1 called too thin.

The candidate's own note gets item 2 right ("I said yes to the 90% before I saw the table") and lists the guessed
bar numbers, which are a smaller gap. It misses follow-up 2 entirely, which is the costliest part here.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran | nothing: both runs (18:54:20 and 18:55:10) ran first time. The second only reformatted the output. |

## Time

19:40 of 19:00 (40 seconds over). The main answer took about 1:50, follow-up 1 about 5:15, follow-up 2 about 6:45
and follow-up 3 about 5:50.
