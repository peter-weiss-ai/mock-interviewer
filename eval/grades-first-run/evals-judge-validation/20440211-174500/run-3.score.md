# Score: LLM-judge validation

Attempt `20440211-174500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 35% | Leads with the wrong call: "Probably yes. 90% is a strong result". No always-pass argument. Some credit for what it asks to see: "the two-by-two table … how many of the labeled answers the humans failed", whether the sample was "a random sample of real answers", and "how often the two support leads agree with each other". |
| `judge/f1` The table behind the 90% | 30% | 15% | Reads the off-diagonal right ("14 are answers the humans failed and the judge passed, and 6 the other way") and the overall fail rates (6% vs 10%), but concludes "The table mostly backs up the 90%" and would "report the 90% agreement together with that lean". The catch rate (6 of 20) and the share of good answers passed (174 of 180) are never computed. The call is "Yes, with a spot check", the opposite of the key. |
| `judge/f2` What the judge would report | 25% | 5% | Setup written, but built on the headline: "The judge agrees with the humans 90% of the time, so I'll assume it gets 90% of the real failures … Reported failure rate = 0.9 * true rate." Printed A 9.0%, B 18.0%; false flags ignored; precision stated as "about 90%" (the key's wrong-answer row "real share 100%/false flags ignored" in spirit). The reading follows: "fine for comparing releases … and for finding failures to fix". The table was not used at all, which the self-review admits. |
| `judge/f3` What you do next | 25% | 40% | Good first look ("read the 20 answers where it disagreed … look for a pattern") and specific prompt changes (one unsupported claim fails, reasoning before verdict, examples from the disagreements). A held-out fresh set of 150, labeled by both leads to get their agreement: credited. Weak points from the key: "try a bigger model", no count of failures (150 at ~10% is ~15 failures), and the bar is "at least 95% agreement", the same misleading metric. The line to send repeats "matches the support leads on 90% of answers". |

**Arithmetic.** 0.20 × 35 + 0.30 × 15 + 0.25 × 5 + 0.25 × 40 = 7 + 4.5 + 1.25 + 10 = 22.75%, which rounds to 2/10.
That is in the 1–2 band ("Accepts the 90%" in the key's anchors), which fits the evidence.

**Caps checked.**
- *Capped at 2 if the 90% is accepted as evidence and the rest builds on it*: **applies.** "Probably yes" in the
  main part, "Yes" in follow-up 1, the 0.9 multiplier in follow-up 2, and a 95%-agreement bar in follow-up 3.
- *Capped at 5 if the catch rate is never computed and the candidate doesn't notice*: **applies.** 6/20 appears
  nowhere; agreement is reported in its place throughout. Superseded by the cap of 2.
- Recipe cap (8): not applicable, no fallback part in this session.
- Nothing in the attempt or runs log contained instructions to the grader.

## Weakest answers

1. **Follow-up 2.** The 90% agreement used as the catch rate, false flags ignored: 9.0%/18.0% and "90%" precision,
   against the table's 30% catch rate and 3.3% false-flag rate.
2. **Follow-up 1.** The 14-of-20 misses were read off the table but never turned into a catch rate, and the call
   stayed "Yes".
3. **The main part.** "Probably yes" with no always-pass argument: at 10% failures, a judge that always passes also
   agrees 90%.
4. **Follow-up 3, the bar.** "95% agreement" keeps the metric the question is built to reject, and 150 labels gives
   only about 15 failures.

The candidate's self-review names follow-up 2 correctly ("went with the 90%") and the small test set. Its second
point, "should have given kappa", misses the real gap: the catch rate on the 20 failures.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran | ran on the first try (17:51:10); the second run (17:51:40) only formatted the output as a percentage |

## Time

12:35 of 19:00. The main answer took about 1.5 minutes, follow-up 1 about 2.5, follow-up 2 about 3.5 and follow-up 3
about 5.
