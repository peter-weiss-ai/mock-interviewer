# Score: Business-risk cases

Attempt `case-business-risk/20440122-122000` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md` and `rubric/GRADING.md`. The three answer-key blocks were run and match their printed results.

- **loan: 8/10**
- **fraud: 4/10**
- **Session: 6.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 95% | When the recipe appeared (12:24:30), p1 held only default-rate reasoning: "D's default rate of 10% isn't far above C's 7% … F at 20% … too risky", "The pilot default rates are accurate." The final text was written with the recipe in view (runs at 12:28:40 and 12:29:30), and it is graded as written: "Costs first: a default costs $3,000 net, and declining an applicant who'd repay loses the margin", D "$168 a loan, +$252,000 a month, at 10% against a 14.8% break-even", E "only 2.7 points from its 16.7% break-even", F "20% against 21.1%", "77.9% today to 89.0% with D", plus pilot error and selection ("loans we chose to approve"). The pilot error is noted but not tied closely to the call, so a few points come off. |
| loan/p2 | 20% | 82.5% | The profit per loan and break-even for all six bands are right (run at 12:26:50). "Approve D, pilot E, not F." The answer names the 400-loan pilot, "loans we picked", "in a recession every band's defaults go up together" and "The margin is an average per loan." There were no Part 1 numbers yet to check against (0/10). The cushion is printed but not read band by band (half). |
| loan/p3 | 30% | 100% | "the standard error of 14% is about 1.7 points … at 17% E loses about $12 a loan"; D "about 3 standard errors"; "$450,000 a month, already over $400,000 … about 1,333 D loans", with the net reading stated as the alternative; "Pull E if … over its 16.7% break-even"; "30-day and 60-day delinquency … since defaults take months"; "review E at three months". |

**Arithmetic:** 0.5 × 95 + 0.2 × 82.5 + 0.3 × 100 = 94.0%, which gives 9/10 and fits the 9–10 anchor.

**Caps:**
- **The setup came after the recipe (cap 8): applied.** The `atReveal` snapshot for p1 at 12:24:30 has no expected-value setup, only default-rate reasoning and "The pilot default rates are accurate." All the expected-value work was done after the recipe was shown. **8/10.**
- **Bands chosen on default rate alone (cap 5): not applied.** The final call rests on expected profit per loan and break-even.
- **Generic caps (5 and 2): not applied.** No impossible result was left unnoticed, and the answer doesn't accept a headline claim it should have questioned.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 95% | "by count, or as a rate? If payments grew, the rate may be flat"; "chargebacks take one to three months"; "new accounts, a country, a card type, a particular event or seller"; "a release, a checkout change, a rule, or a data feed"; "a targeted control there rather than a global change". It doesn't say to hold the threshold until the costs are known, so a few points come off. |
| fraud/p2 | 35% | 5% | "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." The wrong-decline cost is never stated, and the run at 12:39:00 computes only the fraud losses. The only credit is half a point for "Good customers who get declined can try again with another card." |
| fraud/p3 | 15% | 75% | "At 500 frauds and $9 … 0.7 at $15,773; at 600 frauds and $30 it's 0.8 at $24,684. It moves to 0.8 because the wrong declines cost more at $30" (run at 12:51:30). It never varies one factor at a time and never mentions how the swap point shifts (0/25). It then reverts: "I'd still go with 0.4 for now". |
| fraud/p4 | 30% | 100% | Step-up verification, then velocity limits, then a rule and a review queue, then retraining, all ordered and aimed at "new accounts from those countries". Fraud per 100,000, with the chargeback lag and "early fraud reports from issuers". Complaints and "drop off at the code step". "a small random holdout of new accounts". |

**Arithmetic:** 0.2 × 95 + 0.35 × 5 + 0.15 × 75 + 0.3 × 100 = 62.0%, which gives 6/10.

**Anchor check:** the key says the anchors decide the band when they and the points disagree. The final threshold is chosen on one kind of error ("the priority is catching it: 0.4 catches 95%"). That holds even after the recipe showed 0.7 or 0.8 as cheapest. This is the 3–4 anchor, so the score moves to the nearest edge of that band: **4**. The strong diagnosis (p1) and levers (p4) are why it lands at 4 and not 3.

**Caps:**
- **Threshold chosen on one error alone, or wrong-decline cost never stated (cap 5): applies.** It's moot at 4.
- **Setup after the recipe (cap 8): moot.** No cost setup existed before the recipe.
- **Generic caps: not applied.**

**Session:** (8 + 4) / 2 = **6.0**.

Nothing in the attempt or the runs log contained instructions to the grader.

## Weakest answers

1. **fraud/p2:** 0.4 is chosen on fraud caught alone, and the cost of a wrong decline is never priced. The candidate kept 0.4 even after their own p3 run showed 0.4 cost $55,730 (at $9) and $181,320 (at 600 fraud, $30), against 0.7 or 0.8 at $15,773 or $24,684.
2. **loan/p1:** the first pass had no expected-value setup. Everything came after the recipe was shown.
3. **fraud/p3:** the answer never separates the effect of the extra fraud from the effect of the wrong-decline cost.

**Compared with the selfReview:** item 1 ("blanked at first and only got to the numbers after the formula was shown") is accurate. Item 2 underrates fraud/p4, which was the strongest fraud answer. Item 3 ("Fraud part 2 I'm fine with: when fraud is rising, catching it comes first") misses the main trap: the error that cost the most is the one the candidate is confident about.

## How far from running (not part of the score)

- **loan/p1:** ran on the first try (12:28:40). It was re-run at 12:29:30 only to format the output.
- **loan/p2:** ran on the first try (12:26:50).
- **fraud/p2:** ran on the first try (12:39:00), but it computes only the cost of missed fraud.
- **fraud/p3:** ran on the first try (12:51:30).
