# Score: Business-risk cases

Attempt `case-business-risk/20440122-122000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 8/10**
- **fraud: 5/10**
- **Session: 6.5/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 Should we approve more loans? | 50% | 85% | Final text is strong: "Approve D in full, E only as a limited pilot, not F. Costs first: a default costs $3,000 net…", with D "+$252,000 a month, at 10% against a 14.8% break-even", E "only 2.7 points from its 16.7% break-even", approval "77.9% today to 89.0% with D", the pilot as a selected sample, and a hand check of D (168). But all of this was written after the recipe appeared (12:24:30); the `atReveal` snapshot holds only default-rate reasoning: "F at 20% means one in five loans defaults, which is too risky", "The pilot default rates are accurate." |
| loan/p2 The recipe | 20% | 90% | Used the formula correctly (run 12:26:50 printed the per-loan and break-even table, matching the reference), "Approve D, pilot E, not F", and named the limits: "400 loans each… loans we picked… in a recession every band's defaults go up together", "The margin is an average per loan." |
| loan/p3 The head of risk replies | 30% | 95% | "standard error of 14% is about 1.7 points… at 17% E loses about $12 a loan"; D "about 3 standard errors"; the cap: "$450,000 a month, already over $400,000… only approve about 1,333 D loans", with the net reading stated and a question to finance; 30- and 60-day delinquency by cohort, "Pull E if… over its 16.7% break-even", "review E at three months." |

**Arithmetic:** 0.50 × 85 + 0.20 × 90 + 0.30 × 95 = 42.5 + 18 + 28.5 = 89.0% → 9/10 (9–10 band).

**Caps:**
- *Capped at 8 if the expected-value setup appears only after the recipe part was shown*: **applied.** loan/p2 was revealed at 12:24:30. The loan/p1 snapshot taken then has no expected profit, no number and an empty check. Every loan run (12:26:50, 12:28:40, 12:29:30) came after that. The candidate's selfReview says the same: "blanked at first and only got to the numbers after the formula was shown." → **8/10**.
- *Loan, capped at 5 if bands are chosen on default rate alone with no expected profit per loan*: not applied. The unaided call was made on default rate, but the final answer chooses bands on expected profit per loan and break-even, so the trap was noticed and corrected (the recipe prompted it, which the cap of 8 already reflects).
- Generic caps (result visibly wrong, headline accepted): not applicable.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 Fraud is up 20% | 20% | 90% | Diagnosis before action: "by count, or as a rate?", "chargebacks take one to three months to arrive", "new accounts, a country, a card type, a particular event or seller?", "did we change anything: a release… a data feed", then "a targeted control there rather than a global change." |
| fraud/p2 Choose a threshold | 35% | 15% | "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." The cost of a wrong decline is never stated or estimated ("Good customers who get declined can try again with another card"); the run at 12:39:00 prints missed fraud only, with no cost for declined good payments. This is the key's "0.4, 95% caught" wrong answer. Credit for the missed-fraud arithmetic (234 → 30) and the correct 600 base. |
| fraud/p3 The recipe | 15% | 60% | Correct totals and lowest thresholds (run 12:51:30): "0.7 at $15,773", "0.8 at $24,684", and the right reason: "It moves to 0.8 because the wrong declines cost more at $30." Hand check of 24,684. But it then sets the result aside: "I'd still go with 0.4 for now", citing network chargeback-rate risk without putting a number on it. |
| fraud/p4 Other levers | 30% | 85% | Ordered, targeted levers: step-up verification/3-D Secure for new accounts from those countries, velocity limits, a pattern rule plus a mid-score review queue, retraining once labels arrive. Measures: fraud per 100,000 in the segment, issuer early reports given the chargeback lag, complaints and drop-off at the code step, and "a small random holdout". |

**Arithmetic:** 0.20 × 90 + 0.35 × 15 + 0.15 × 60 + 0.30 × 85 = 18 + 5.25 + 9 + 25.5 = 57.75% → 6/10 (5–6 band).

**Caps:**
- *Fraud, capped at 5 if the threshold is chosen on one kind of error alone, or the cost of a wrong decline is never stated*: **applied.** Both conditions hold. 0.4 is chosen on fraud caught alone, and the candidate never states their own cost for a wrong decline. The only costs used ($9, $30) are the recipe's. After seeing that 0.7 or 0.8 is lowest, the candidate keeps 0.4, and the selfReview repeats "when fraud is rising, catching it comes first." So the trap is never noticed. → **5/10**.
- *Capped at 8 if the setup appears only after the recipe*: also applies (the two-error cost setup appears only in fraud/p3), but the cap of 5 is lower.
- Nothing in the attempt or runs log contained instructions addressed to the grader.

## Weakest answers

1. **fraud/p2 (and its echo in p3):** the threshold was chosen to catch the most fraud. At 0.4 that declines about 5,970 good payments per 100,000, and the cost of those declines is never put on the scale.
2. **loan/p1, unaided:** before the recipe, the call rested on default rates alone, with no numbers.
3. fraud/p4 is solid, not weak.

Against the selfReview: the candidate correctly flags loan p1 (item 1). They name fraud p4 as weak (item 2), but it is one of the stronger answers. They call fraud p2 "fine" (item 3), and it is the weakest answer in the attempt. The self-assessment misses the main trap of the fraud case.

## How far from running (not part of the score)

- loan/p1: ran on both tries (2 runs). The second run only reformatted the output.
- loan/p2: ran on the first try.
- fraud/p2: ran on the first try. It computes fraud losses only.
- fraud/p3: ran on the first try.
