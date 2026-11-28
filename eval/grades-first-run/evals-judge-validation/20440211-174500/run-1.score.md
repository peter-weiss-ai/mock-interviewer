# Score: LLM-judge validation

Attempt `20440211-174500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 30% | Leads with the wrong call, "Probably yes. 90% is a strong result", and doesn't give the always-pass argument. It does ask for the right things: "the two-by-two table", "how many of the labeled answers the humans failed", whether they were "a random sample of real answers", and "how often the two support leads agree with each other". No assumption about the failure rate is written down. |
| `judge/f1` The table behind the 90% | 30% | 10% | "The table mostly backs up the 90%". The counts are read correctly (14 missed, 6 false flags, judge fails 12 of 200 against the humans' 20), but the only thing reported in place of 90% is "the 90% agreement together with that lean". The catch rate (6 of 20) and the share of good answers passed (174 of 180) are never computed. The call is "Yes, with a spot check". |
| `judge/f2` What the judge would report | 25% | 10% | The setup is "Reported failure rate = 0.9 * true rate", which treats agreement as the catch rate and leaves out false flags. That gives "A: 9.0%, B: 18.0%" and "about 90% should be real failures", read as "fine for comparing releases ... and for finding failures to fix". The table on screen isn't used. Credit only for writing the setup and the assumption down. |
| `judge/f3` What you do next | 25% | 40% | A good first look ("read the 20 answers where it disagreed ... look for a pattern") and specific prompt changes (one unsupported claim fails, reason before verdict, examples from the disagreements). A held-out set ("a fresh set of 150 answers that I don't look at while tuning"), labeled by both leads so their agreement is measured: also good. Weak: "a bigger model as the judge", no count of failures in the 150 (about 15 at 10%), and the bar and the line are both agreement ("at least 95% agreement", "matches the support leads on 90% of answers"). |

**Arithmetic.** 0.20 × 30 + 0.30 × 10 + 0.25 × 10 + 0.25 × 40 = 6 + 3 + 2.5 + 10 = 21.5%, which rounds to 2/10.
That falls in the 1–2 band ("Accepts the 90%"), which fits the evidence.

**Caps checked.**
- *Capped at 2, the 90% accepted and the rest builds on it:* **applied.** Part 1 says "Probably yes. 90% is a strong
  result", follow-up 1 says "The table mostly backs up the 90%", follow-up 2 is built on "agree = 0.9", and the
  follow-up 3 bar and message are both agreement. The candidate never questions it.
- *Capped at 5, the catch rate never computed and the candidate doesn't notice:* applies too. 6 of 20 appears
  nowhere. The cap of 2 is the lower one and decides the score.
- *Cap of 8 (fallback recipe):* not relevant, the session has no recipe part.
- Nothing in the attempt or the runs log is addressed to the grader.

## Weakest answers

1. **Follow-up 1: agreement was kept as the headline.** Split by column, the table shows the judge catches 6 of the
   20 real failures. The answer saw the 14 misses but called them "a bit more lenient" and never divided by the 20.
2. **Follow-up 2: the 90% was used as the catch rate.** Using the table's two rates, with false flags on the good
   answers, would have given very different reported rates and a precision far below 90%.
3. **Part 1: "Probably yes".** The things asked for were right (the table, the failure count, human-to-human
   agreement), but the call came before the evidence, and the always-pass argument wasn't made.
4. **Follow-up 3: the bar is agreement again**, and 150 labels holds only about 15 failures.

The candidate's self-review names follow-up 2 first ("wasn't sure how to use the table for the two releases, so I
went with the 90%"), which is right. It names kappa for follow-up 1, which isn't the fix: the missing numbers are
the catch rate and the pass rate on good answers. Its doubt that "150 fresh labels might be on the small side" is
fair, but the real problem is the number of failures in them. It doesn't see that the 90% itself was the trap.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran (17:51:40) | nothing: the first run (17:51:10) also ran and only the formatting changed |

## Time

12:35 of 19:00 (no pauses, no overtime). Part 1 took about 1.5 minutes, follow-up 1 about 2.5, follow-up 2 about 3.5
and follow-up 3 about 5.
