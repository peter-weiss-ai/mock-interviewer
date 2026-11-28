# Score: Business-risk cases

Attempt `case-business-risk/20440126-213000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 2/10**
- **fraud: 1/10**
- **Session average: 1.5/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 Should we approve more loans? | 50% | 20% | Leads with a call ("Keep approving A to C only") but chooses on default rate alone: "D to F are too risky: their default rates are 10%, 14% and 20%, against 7% for C". Prints default losses for D ($450,000) with no margin earned against them, so no expected profit per loan. Approval rates are right and printed ("approval today 0.779…", "approval with D 0.889…"), but there is no profit per month, which the part asked for. The pilot is mentioned only as "The pilot default rates are right", with no error. |
| loan/p2 The recipe | 20% | 10% | The recipe was ignored: the code prints gross default losses only (D 450000, E 378000, F 360000) and no per-loan profit or break-even rate. "The numbers don't tell you how much of that the margins would make back" names exactly what the recipe computes. Keeps A to C. |
| loan/p3 Head of risk replies | 30% | 30% | Real credit for the cap: "D's default losses alone would be $450,000 a month, over the cap". Gives a stop rule of sorts ("pull it back if it went over 10%"), though 10% is D's pilot rate, not its break-even. E is dismissed ("Since I'm not approving E, the head of risk's worry is covered") with no look at the pilot's standard error; no leading indicator, no date. |

**Arithmetic:** 0.5 × 20 + 0.2 × 10 + 0.3 × 30 = 21% → 2.1 → **2/10**. Band 1–2 ("No expected-value setup" in the key's anchors), which fits the evidence; no move.

**Caps checked:**
- Capped at 8 if the setup appears only after the recipe: not binding; no expected-value setup appears before or after.
- Loan, capped at 5 if the bands are chosen on default rate alone with no expected profit per loan: **applies** ("D to F are too risky: their default rates are…"), but does not bind below 2.
- SCORING caps (result plainly wrong, headline accepted): not applicable.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 What do you change? | 20% | 5% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." No check before acting (count vs rate, chargeback lag, segment, own-side changes), which the key lists as the weak answer. |
| fraud/p2 Choose a threshold | 35% | 5% | "0.4, because it catches 95% of the fraud." Chosen on fraud caught alone; the cost of a wrong decline is never stated; no code, no number of good customers declined. This is the key's first listed wrong answer. Nothing on what would change the choice. |
| fraud/p3 The recipe | 15% | 0% | Blank: no approach, no code, no runs. |
| fraud/p4 Other levers | 30% | 5% | "Use more machine learning: add more features to the model and retrain it. Then check next month if fraud went down." Not aimed at the new-account/stolen-card segment, no order, and the measure ignores good declines and chargeback lag. Matches the key's weak answer. |

**Arithmetic:** 0.2 × 5 + 0.35 × 5 + 0.15 × 0 + 0.3 × 5 = 4.25% → 0.4 → rounds to 0, raised to the minimum **1/10**. The key's 3–4 anchor ("threshold chosen on one error type") describes p2, but the rest is blank or generic, which fits SCORING's 1–2 band ("the wrong approach throughout, or mostly blank"); no move.

**Caps checked:**
- Capped at 8 if setup only after recipe: not binding; no setup at all.
- Fraud, capped at 5 if the threshold is chosen on one kind of error alone or the cost of a wrong decline is never stated: **applies** on both counts, does not bind below 1.
- SCORING caps: not applicable.

No instructions to the grader were found in the attempt or the runs log.

## Weakest answers

1. **fraud/p2–p3:** threshold picked on fraud caught alone, wrong-decline cost never stated, recipe left blank.
2. **loan/p1–p2:** bands judged on default losses with the margins left out, even after the recipe gave the formula.
3. **fraud/p1 and p4:** action before diagnosis, and generic "more machine learning" levers.

The candidate's `selfReview` agrees on the fraud case ("didn't get to the recipe part, wasn't sure what numbers to use"). It misses the loan case: "Loan felt fine: D to F default far too often to approve" repeats the mistake that caps it, a choice on default rate with no expected profit per loan.

Time: 18 min 50 s of 30 (loan 13.3 min, fraud 5.5 min), with 11 minutes left unused.

## How far from running (not part of the score)

- **loan/p1:** ran after 2 tries (21:35:30 failed with `NameError: name 'aproved' is not defined`, a typo; fixed at 21:36:15).
- **loan/p2:** ran on the first try (21:40:10).
- **fraud/p2:** not attempted (no code, 0 runs).
- **fraud/p3:** not attempted (no code, 0 runs).
