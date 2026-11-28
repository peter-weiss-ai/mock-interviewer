# Score: LLM-judge validation

Attempt `20440122-184500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 15% | Before the table was shown, the answer accepted the headline: "Honestly, 90% is a good number... I'd say yes: let it grade every release". It has no always-pass argument, no question about how many answers failed, and no request for the catch rate. Some credit goes to asking whether the sample is "big enough to trust" and whether the disagreements are "all one type of answer". The candidate also raised human-to-human agreement, but only to wave it away ("I doubt the support leads agree with each other much more than that"). The line "Edit after seeing the table: no" is not in the `atReveal` snapshot (taken at +1:50), so it was written with follow-up 1 in view and earns no credit here (guardrail 4). |
| `judge/f1` The table behind the 90% | 30% | 90% | Both rates use the right denominators: "caught only 6 of them, 30%, so it misses 14 of the 20" and "passed 174 of 180, 96.7%". It gives the always-pass argument ("A judge that said pass to everything would agree on 180 of 200 too, exactly the same 90%") and flags the thin base ("only 20 failures, so it could be off by a lot either way"). The call is right: "No. It misses most of the failures." It gives no interval for the 30% and doesn't mention precision (6 of 12). |
| `judge/f2` What the judge would report | 25% | 25% | The setup leaves out false flags: "Reported failure rate = what it catches / 1,000". It reports "3.0%" and "6.0%", and says "Of A's flags, 100% are real failures". The key lists both as known wrong answers ("false flags forgotten", "false flags ignored"). The reading built on them is also wrong: "keeps the ratio (B is still twice A)" and "you can trust anything it flags". The table in follow-up 1 showed 6 of the judge's 12 flags were good answers. Credit goes to multiplying the catch rate by the true failure counts (100 and 200), to the stated assumption that "the 30% carries over", and to "it only finds 3 in 10". |
| `judge/f3` What you do next | 25% | 70% | A good first look ("look at the 14 failures it missed and see what they have in common") and a specific change: a stricter criterion plus examples taken from the misses. The plan is a held-out fresh batch ("200 answers that I don't use while changing the prompt"), but it gives no count of failures. At about a 10% failure rate that is about 20, the same thin base criticized in follow-up 1. The candidate adds human-to-human agreement on "the same 50 or so" as the target. The bar is named ("at least 80% of real failures and ... at least 90% of good answers"), with no interval or floor. The one-line message is good ("catches only 3 in 10 real failures, so we're keeping hand-labeling"), but it leaves out the pass rate and the counts. |

**Arithmetic.** 0.20 × 15 + 0.30 × 90 + 0.25 × 25 + 0.25 × 70 = 3 + 27 + 6.25 + 17.5 = 53.75%, which rounds to 5/10.
That is in the 5–6 band. It matches the key's anchor: the candidate "sees that agreement misleads" (in follow-up 1),
but "slips in the 1,000-answer arithmetic and doesn't notice". Here the false flags are dropped entirely. The score
is not moved within the band, because the unaided first answer accepted the 90%.

**Caps checked.**
- *Capped at 2 if the 90% is accepted and the rest builds on it:* not applied. The main answer accepted it, but the
  rest of the attempt doesn't build on it. Follow-up 1 rejects it with the always-pass argument.
- *Capped at 5 if the catch rate is never computed:* not applied. 30% (6 of 20) is in follow-up 1.
- *Capped at 5 if the main trap is missed and never noticed:* not applied. The trap is noticed in follow-up 1.
- *Capped at 8 if the setup came only after a recipe:* not applicable, because this session has no recipe part.
- *Capped at 5 if a result could have been seen to be wrong and nothing says so:* applies, with no effect. In
  follow-up 2, "100% are real failures" contradicts the candidate's own follow-up 1 figure: the judge flagged 6 of the
  180 good answers. Nothing in the attempt notices this. The score is already 5.
- The attempt contains no instructions aimed at the grader.

## Weakest answers

1. **The main answer.** It said yes to the 90% without asking how many of the labeled answers failed. Even
   unaided, the always-pass argument should come first.
2. **Follow-up 2, the false flags.** It drops the 3.3% of good answers the judge flags (6 of 180). With those
   included, the reported rates are not 3.0% and 6.0%, a flag is not certain to be real, and the "B is still twice A"
   reading doesn't hold. The candidate had the 96.7% figure in hand from follow-up 1.
3. **Follow-up 3, the test set size.** 200 fresh labels gives about 20 failures, too few for the bar of 80% to be
   tested with a usable interval.

The candidate's own note names the first answer ("I said yes to the 90% before I saw the table") and the guessed
bar. It does not name follow-up 2, which cost the most points after the first answer.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran (18:55:10) | nothing; both runs (18:54:20 and 18:55:10) ran, and the second only reformatted the output |

## Time

19:39 of 19:00 (40 s over). The main answer took about 1:50, follow-up 1 about 5:15, follow-up 2 about 6:45 and
follow-up 3 about 5:50.
