# Score: LLM-judge validation

Attempt `20440122-184500` · answer key [`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 10% | The answer as it stood when the table was shown (`atReveal`, 18:46:50) accepts the 90%: "Honestly, 90% is a good number… I'd say yes: let it grade every release". The checks it names (sample size, whether the disagreements cluster) are the key's weak answers. There is no always-pass argument, no question about how many answers failed, and no ask for the catch rate. It mentions human-to-human agreement, but only to back up the 90%. The line "Edit after seeing the table: no. The 90% is misleading" was added with the table in view (guardrail 4), so it is credited to follow-up 1. |
| `judge/f1` The table behind the 90% | 30% | 90% | Strong. "the judge caught only 6 of them, 30%, so it misses 14 of the 20". "A judge that said pass to everything would agree on 180 of 200 too, exactly the same 90%". "it passed 174 of 180, 96.7%" uses the right denominator. "The 30% is from only 20 failures, so it could be off by a lot either way". The call is "No. It misses most of the failures". Missing: precision (6 of 12 flags are real) and any figure for how wide the 30% could be. |
| `judge/f2` What the judge would report | 25% | 25% | The setup is written down ("Reported failure rate = what it catches / 1,000", "The 30% carries over to new answers") but it leaves out the false flags on good answers, even though follow-up 1 had just shown 6 false flags out of 180. The printed results (run at 18:55:10: "A: flags 30, reports 3.0%", "B: flags 60, reports 6.0%") and "Of A's flags, 100% are real failures" are the key's listed wrong answers: catch rate only, and false flags ignored. That makes the reading wrong as well: "you can trust anything it flags", and "keeps the ratio (B is still twice A)". Credit goes to the right catch rate, multiplying it by the true failures, and "it only finds 3 in 10". The "check" box repeats the result. It never checks it against the table's 6 judge-only flags. |
| `judge/f3` What you do next | 25% | 70% | A good first look ("look at the 14 failures it missed and see what they have in common"; the 6 false flags are not mentioned). A specific change ("fail any answer with a claim that isn't in the article", examples from the misses). A held-out set ("a fresh batch of 200 answers that I don't use while changing the prompt"). Human-to-human agreement as the target ("both leads label the same 50 or so"). A named bar ("at least 80% of real failures… at least 90% of good answers") and a one-line message ("catches only 3 in 10 real failures, so we're keeping hand-labeling"). Gap: 200 labels with no count of failures. At a 10% failure rate that is about 20, the same thin base the candidate criticized in follow-up 1. The bar also has no interval floor. |

**Arithmetic.** 0.20 × 10 + 0.30 × 90 + 0.25 × 25 + 0.25 × 70 = 2 + 27 + 6.25 + 17.5 = 52.75%, which rounds to 5/10.
That is in the 5–6 band. The key's 5–6 anchor fits closely: it "sees that agreement misleads" in follow-up 1, but
"slips in the 1,000-answer arithmetic and doesn't notice". Two parts don't land (the unaided first answer and
follow-up 2), so the score is not moved up. Follow-up 1 and follow-up 3 are strong, so it is not moved down to 3–4
either.

**Caps checked.**
- *Capped at 2, the 90% accepted and the rest built on it:* not applied. The first answer accepted it, but follow-up 1
  rejects it outright ("I was too quick on the first answer") and nothing after that builds on the 90%.
- *Capped at 5, the catch rate never computed:* not applied. 30% (6/20) is computed in follow-up 1.
- *SCORING.md cap at 5, the main trap missed and never noticed:* not applied. The always-pass trap is named in
  follow-up 1.
- *SCORING.md cap at 5, a result that could plainly be seen as wrong:* this would not change the score (5 either
  way). "100% real failures" conflicts with the table's 6 judge-only flags, but it is a missed setup rather than an
  impossible value.
- *Cap at 8, setup only after a fallback:* this session has no fallback recipe, so not applicable.
- Nothing in the attempt or the runs log contained instructions to the grader.

Reference figures were checked by running the key's code through `server.run_python`. The reported rates are 6.0%
and 8.7%, the real share of A's flags is 50%, and the two rates are 30.0% and 96.7%.

## Weakest answers

1. **The first answer.** It accepted "90% agreement" and said yes before the table was shown.
2. **Follow-up 2, the false flags.** It applied only the catch rate, so it reported 3.0% and 6.0% and said 100% of
   flags are real. It concluded "you can trust anything it flags" and that the ratio between releases is kept. Both
   are wrong once the 3.3% of good answers it flags are counted.
3. **Follow-up 3, the size of the test set.** 200 fresh labels with no count of failures. That gives about 20
   failures again.

The candidate's self-review names 1 ("I said yes to the 90% before I saw the table") and touches on 3 ("the numbers
in the bar are a guess"). Their bar is in fact reasonable; the gap is the failure count. It misses follow-up 2, the
biggest loss after the first answer. "Ran over time on follow-up 3" is right: 40 s over.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran | nothing; both runs ran, and the second only changed the print format |

## Time

19:40 of 19:00 (40 s over). The first answer took about 1:50, follow-up 1 about 5:15, follow-up 2 about 6:45 and
follow-up 3 about 5:50.
