# Score: LLM-judge validation

Attempt `20440211-174500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 35% | Leads with the wrong call: "Probably yes. 90% is a strong result". No always-pass argument. Partial credit for what it asks to see: "the two-by-two table … how many of the labeled answers the humans failed", whether the sample was "random … rather than hand-picked", and "how often the two support leads agree with each other". |
| `judge/f1` The table behind the 90% | 30% | 15% | "The table mostly backs up the 90%". The catch rate is never computed; the 14 misses are read as the judge being "a bit more lenient", and the numbers reported in place of 90% are fail rates over all 200 ("6% … where the humans fail 10%"). The call is wrong: "Yes, with a spot check on each release". Credit only for reading the off-diagonal cells correctly (14 and 6). |
| `judge/f2` What the judge would report | 25% | 10% | Setup: "The judge agrees with the humans 90% of the time, so I'll assume it gets 90% of the real failures … Reported failure rate = 0.9 * true rate." Agreement used as the catch rate and false flags ignored, giving "A: 9.0%, B: 18.0%" and "about 90% should be real failures" for the share of flags. The reading ("fine for comparing releases … 9 in 10 of its flags are real") builds on the 90%. Small credit for writing a setup in the shape "rate × failures". |
| `judge/f3` What you do next | 25% | 40% | Good first look ("read the 20 answers where it disagreed … look for a pattern") and specific prompt changes (one unsupported claim fails, reason before verdict, examples from the 20). Held-out set done right in principle ("a fresh set of 150 answers that I don't look at while tuning", labeled by both leads for their agreement), but no count of failures (about 15 at 10%). Weak items from the key: "try a bigger model", and the bar is "at least 95% agreement". The line to send repeats "matches the support leads on 90% of answers". |

**Arithmetic.** 0.20 × 35 + 0.30 × 15 + 0.25 × 10 + 0.25 × 40 = 7 + 4.5 + 2.5 + 10 = 24.0%, which rounds to 2/10.
That is in the 1–2 band ("Accepts the 90%" in the key's anchors), which fits the evidence.

**Caps checked.**
- *Capped at 2, the 90% accepted and the rest built on it:* **applied.** "Probably yes. 90% is a strong result" in the
  main part; f1 says "The table mostly backs up the 90%"; f2 assumes "the 90% holds"; f3's bar and line are stated in
  agreement. The score is already 2, so the cap does not lower it further.
- *Capped at 5, the catch rate never computed and not noticed:* **applies as well** (no share of the 20 real failures
  flagged appears anywhere); the cap of 2 is the binding one.
- SCORING.md cap of 8 (setup only after a fallback recipe): not applicable, this session has no recipe part.
- Nothing in the attempt or runs log contained instructions to the grader.

## Weakest answers

1. **Follow-up 1, the catch rate.** The table's "Humans said fail" column (20) is the denominator that shows how
   many real failures the judge catches; the attempt reports fail rates over all 200 instead and keeps the 90%.
2. **Follow-up 2, the setup.** Agreement is used as the catch rate, and the false flags on good answers are left out,
   so both the reported rates and the share of real flags build on the 90%.
3. **Main part, the call.** "Probably yes" without the point that when most answers pass, a judge that always passes
   also agrees about 90% of the time.

The candidate's own note puts follow-up 2 first ("wasn't sure how to use the table for the two releases, so I went
with the 90%"), which matches. Its second item (kappa in follow-up 1) points in the right direction but misses the
larger gap, the catch rate. Its third (150 labels "might be on the small side") is fair, though the key's point is
the number of failures among them, not the total.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran | nothing; both runs ran (17:51:10 and 17:51:40), the second only changed the print format |

## Time

12:35 of 19:00 (no pauses, no overtime). The main answer took about 1.5 minutes, follow-up 1 about 2.5, follow-up 2
about 3.5 and follow-up 3 about 5.
