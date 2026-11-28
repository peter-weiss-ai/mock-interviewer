# Score: Business-risk cases

Attempt `case-business-risk/20440122-122000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 8/10**
- **fraud: 5/10**
- **Session average: 6.5/10**

The reference blocks in the answer key were run with the Python standard library before grading. Their output matches the key as written, and the candidate's printed numbers match it.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 Should we approve more loans? | 50% | 85% | The final version is strong: "Approve D in full, E only as a limited pilot, not F. Costs first: a default costs $3,000 net…", with $168/$96/$40 a loan, break-evens of 14.8%/16.7%/21.1%, and approval "from 77.9% today to 89.0% with D". It also flags pilot error and selection ("they may be optimistic, since those were loans we chose to approve"), and its check works D out by hand. All of this was written after Part 2 (the recipe) was shown at 12:24:30. The snapshot from before the reveal reasons on default rate alone: "D's default rate of 10% isn't far above C's 7%… F at 20%… too risky", with "The pilot default rates are accurate" as the assumption and no code. Graded as written with the recipe in view (guardrail 4). The recipe cap below covers the order. |
| loan/p2 The recipe | 20% | 95% | The formula is used correctly. The break-even is given as "d = margin ÷ (margin + 3,000)", and the run at 12:26:50 printed every band's profit per loan, break-even and monthly profit. The call is "Approve D, pilot E, not F". The part names three limits from the key: the 400-loan pilot, "loans we picked", and "in a recession every band's defaults go up together". The margin is stated as an average. |
| loan/p3 Head of risk | 30% | 95% | "On 400 loans the standard error of 14% is about 1.7 points… at 17% E loses about $12 a loan. D… break-even is about 3 standard errors above." The cap: "D's expected default losses are… $450,000 a month… we can only approve about 1,333 D loans", with the net reading stated as the alternative and "I'd ask finance which". It names 30- and 60-day delinquency by cohort as the leading signal, gives stop rules ("Pull E if… over its 16.7% break-even… D back if… over about 14%") and a date ("review E at three months"). |

**Arithmetic.** 0.50 × 85 + 0.20 × 95 + 0.30 × 95 = 42.5 + 19.0 + 28.5 = 90.0%, which rounds to 9. That fits the 9–10 band on content.

**Caps checked.**
- *Capped at 8 if the expected-value setup appears only after the recipe was shown*: **applied.** Loan p1 at the reveal (12:24:30) holds only default-rate reasoning. The first run is the Part 2 code at 12:26:50, and the Part 1 runs come at 12:28:40 and 12:29:30, both after the recipe. The candidate's self-review agrees: "only got to the numbers after the formula was shown." **The score is 8.**
- *Capped at 5 if bands are chosen on default rate alone*: not applied. The first instinct was default-rate reasoning, but the final call rests on expected profit per loan and break-even.
- SCORING.md main-trap and impossible-result caps: not applied. The cushion, pilot error and the cap are all addressed, and no printed result is impossible.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 Fraud up 20% | 20% | 90% | The part diagnoses before acting: "by count, or as a rate?", "chargebacks take one to three months", "new accounts, a country, a card type, a particular event or seller?", "did we change anything: a release… a data feed". The first move is "a targeted control there rather than a global change". It names the targeted control but no specific first action. |
| fraud/p2 Choose a threshold | 35% | 20% | "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." This is the key's first wrong answer: the choice is made on fraud caught alone. The run at 12:39:00 priced only missed fraud ("$2,400 lost per 100k" at 0.4). The cost of a wrong decline is never stated. The only nod to it is the assumption "Good customers who get declined can try again with another card." The 5,970 good declines at 0.4 never come up. Credit goes to the correct missed-fraud arithmetic at 600 and to naming a condition for changing the choice ("if fraud dropped back to 500, 0.6 would be enough"). |
| fraud/p3 The recipe | 15% | 60% | The numbers are right and the lowest is named correctly. The run at 12:51:30 printed "lowest 0.7" at 500/$9 ($15,773) and "lowest 0.8" at 600/$30 ($24,684). The reason is correct: "It moves to 0.8 because the wrong declines cost more at $30." The part then overrides its own numbers without quantifying anything: "I'd still go with 0.4 for now", although its printout shows 0.4 at $181,320 against 0.8 at $24,684. It does not say that the extra fraud alone would not move the pick. |
| fraud/p4 Other levers | 30% | 90% | The levers are ordered and targeted: step-up verification or 3-D Secure for new accounts from those countries, then velocity limits, then a rule plus a review queue for the middle of the score range, then retraining once the labels arrive. The measures cover fraud per 100,000 in the segment with the chargeback lag and early issuer reports, harm to good customers ("complaints… drop off at the code step"), and "a small random holdout". |

**Arithmetic.** 0.20 × 90 + 0.35 × 20 + 0.15 × 60 + 0.30 × 90 = 18 + 7 + 9 + 27 = 61%, which rounds to 6.

**Caps checked.**
- *Fraud, capped at 5 if the threshold is chosen on one kind of error alone, or the cost of a wrong decline is never stated*: **applied, on both counts.** The choice was 0.4 on "catches 95% of fraud", and the candidate kept it after the recipe ("I'd still go with 0.4"). No cost for a wrong decline was ever given as the candidate's own estimate; the $9 and $30 came from the recipe. **The score is 5.**
- *Capped at 8 for a setup that came only after the recipe*: this also applies, since the two-sided cost setup first appears in p3, revealed at 12:49:00. The cap of 5 binds.
- SCORING.md impossible-result cap: not applied.

**Session.** (8 + 5) / 2 = **6.5**.

No instructions to the grader were found in the attempt, the runs log or the self-review.

## Weakest answers

1. **fraud/p2 and fraud/p3.** The threshold was chosen on fraud caught alone and never priced the 5,970 declined good customers per 100,000. Even after the candidate's own run showed 0.8 cheapest at $30, they kept 0.4 on an unquantified chargeback-rate argument.
2. **loan/p1, unaided.** Before the recipe, the reasoning used default rate only and printed no number.

Against the self-review: the candidate correctly names item 2 ("blanked at first and only got to the numbers after the formula was shown"). They name the fraud follow-up as weak, but it is one of their strongest parts (90%). They are "fine with" fraud p2 ("when fraud is rising, catching it comes first"), which is the main miss of the session and the reason for the cap at 5.

## How far from running (not part of the score)

- loan/p1: ran on the first try (12:28:40). The second run (12:29:30) only changed the formatting.
- loan/p2: ran on the first try (12:26:50).
- fraud/p2: ran on the first try (12:39:00).
- fraud/p3: ran on the first try (12:51:30).
