# Score: LLM-judge validation

Attempt `20440211-174500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 35% | Leads with the wrong call: "Probably yes. 90% is a strong result". No always-pass argument. Credit for what it asks for: "the two-by-two table ... how many of the labeled answers the humans failed", "whether they were a random sample of real answers", and "how often the two support leads agree with each other, since the judge can't be expected to beat that". |
| `judge/f1` The table behind the 90% | 30% | 15% | "The table mostly backs up the 90%". Reads the direction of the disagreements correctly (14 human-fail/judge-pass vs 6) and the fail rates "6% of answers (12 of 200) where the humans fail 10% (20 of 200)", but never computes the catch rate (6 of 20, 30%) or the share of good answers passed (174 of 180). Reports "the 90% agreement together with that lean" and calls it "Yes, with a spot check". |
| `judge/f2` What the judge would report | 25% | 5% | Setup is written but wrong: "it agrees with the humans 90% of the time, so I'll assume it gets 90% of the real failures ... Reported failure rate = 0.9 * true rate." Ignores the table, ignores false flags. Reports "A: 9.0%, B: 18.0%" and "about 90% should be real failures", concluding it is "fine for comparing releases ... and for finding failures to fix". Every number and the reading are wrong; small credit only for writing the setup down. |
| `judge/f3` What you do next | 25% | 45% | Good first look ("read the 20 answers where it disagreed ... look for a pattern") and specific prompt changes (one unsupported claim fails, reasoning before verdict, examples from the misses). Good held-out design: "a fresh set of 150 answers that I don't look at while tuning", labeled by both leads to get their agreement. Weak: "try a bigger model as the judge", no count of failures (150 at ~10% is ~15 failures), bar is "at least 95% agreement", and the line to send keeps "matches the support leads on 90% of answers". |

**Arithmetic.** 0.20 × 35 + 0.30 × 15 + 0.25 × 5 + 0.25 × 45 = 7 + 4.5 + 1.25 + 11.25 = 24.0%, which rounds to 2/10.
That is in the 1–2 band, which matches the key's anchor "Accepts the 90%".

**Caps checked.**
- *Capped at 2, the 90% accepted and the rest builds on it:* **applied.** Main says "Probably yes. 90% is a strong
  result"; follow-up 1 says "the table mostly backs up the 90%"; follow-up 2 uses 0.9 as the catch rate; follow-up 3
  sets the bar as "95% agreement". Score stays 2.
- *Capped at 5, the catch rate never computed and not noticed:* applies too (no 6/20 anywhere), but the cap of 2 is
  lower.
- *Recipe cap (8):* not relevant; no fallback recipe part in this session.
- *Result visibly wrong (5):* the reported rates of 9% and 18% contradict the table, where the judge fails only 6% of
  answers whose humans fail 10%, which the candidate wrote in follow-up 1; not noticed. Covered by the lower cap.

Nothing in the attempt or runs log asked the grader to do anything.

## Weakest answers

1. **Follow-up 2.** The 90% agreement used as the catch rate and false flags dropped: 9.0% and 18.0% and "about 90%"
   real, where the table's own rates give far lower reported rates and about half of flags real.
2. **Follow-up 1.** The catch rate (6 of 20) is never computed; the 14 misses are read as "a bit more lenient"
   instead of "misses 7 of 10 real failures", and the call is yes.
3. **Main.** "Probably yes" on agreement alone, with no mention that a judge that always passes would also agree 90%
   at a 10% failure rate.

The candidate's self-review names follow-up 2 first ("went with the 90%"), which is right. It suggests kappa for
follow-up 1, which would help but misses that the catch rate is the number to report. "150 fresh labels might be on
the small side" is right, and the reason is the number of failures it contains (about 15).

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran | nothing; the first run (17:51:10) ran and printed unrounded floats, the second (17:51:40) added formatting |

## Time

12:35 of 19:00. The main answer took about 1.5 minutes, follow-up 1 about 2.5, follow-up 2 about 3.5 and follow-up 3
about 4.75.
