# Score: Business-risk cases

Attempt `20440122-122000` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **loan: 8/10**
- **fraud: 5/10**
- **Session average: 6.5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 85% | Before the recipe was shown, the snapshot held only default-rate reasoning: "D's default rate of 10% isn't far above C's 7% ... F at 20% means one in five loans defaults, which is too risky", and "The pilot default rates are accurate." The final text is strong but was written after the recipe: "Costs first: a default costs $3,000 net ... D is $168 a loan, +$252,000 a month, at 10% against a 14.8% break-even. E ... only 2.7 points from its 16.7% break-even", with approval going from "77.9% today to 89.0% with D", and it names pilot error and selection ("loans we chose to approve"). Check: run at 12:29:30 and D traced by hand ("468 − 300 = 168"). |
| `loan/p2` The recipe | 20% | 90% | Run at 12:26:50, which printed every band's profit per loan and break-even (D 168.0, 14.8%; E 96.0, 16.7%; F 40.0, 21.1%). "Approve D, pilot E, not F." What the numbers don't say: "400 loans each, and from loans we picked, and in a recession every band's defaults go up together", and the margin is an average. |
| `loan/p3` Head of risk replies | 30% | 95% | "the standard error of 14% is about 1.7 points, so a true rate of 17% is less than two standard errors away, and at 17% E loses about $12 a loan"; D's break-even is "about 3 standard errors" away. The cap: "$450,000 a month, already over $400,000 ... only approve about 1,333 D loans", with the net-of-margin reading stated as the other possibility. Stop rule: "Pull E if its early delinquency points to a default rate over its 16.7% break-even", 30- and 60-day delinquency by cohort, "review E at three months." |
| `fraud/p1` Fraud is up 20% | 20% | 90% | Checks count against rate, chargeback lag ("one to three months"), where the rise is concentrated ("new accounts, a country, a card type"), and changes on our side ("a release ... a data feed"), then "a targeted control there rather than a global change." It never names a concrete first move, though. |
| `fraud/p2` Choose a threshold | 35% | 20% | "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." The run at 12:39:00 priced missed fraud only. Wrong declines never get a cost: the only mention is "Good customers who get declined can try again with another card." This is the key's first wrong answer ("0.4, '95% caught'"). It does say what would change the choice ("if fraud dropped back to 500, 0.6"), but that is still reasoning on fraud alone. |
| `fraud/p3` The recipe | 15% | 60% | The numbers are right. The run at 12:51:30 found "0.7 at $15,773" and "0.8 at $24,684", and the reason given is correct: "It moves to 0.8 because the wrong declines cost more at $30." Then it overrides its own result: "I'd still go with 0.4 for now", citing an unquantified chargeback-rate concern, even though its own printout shows 0.4 costing 181,320 against 24,684. |
| `fraud/p4` Other levers | 30% | 90% | The levers are ordered and aimed at the segment: step-up verification for new accounts from those countries, velocity limits, a rule plus a review queue for the middle of the score range, then retraining. It measures fraud per 100,000 in the segment, allows for the chargeback lag with issuer reports, tracks harm to good customers through complaints and drop-off at the code step, and keeps a random holdout. |

## Arithmetic and caps

**Loan.** 0.5 × 85 + 0.2 × 90 + 0.3 × 95 = 42.5 + 18 + 28.5 = 89%, which rounds to 9. Two caps were checked:
- **Cap at 8 (setup only after the recipe): applied.** At p2's reveal (`atReveal.at` 2337078270000), p1 held only default-rate reasoning and no code. The p2 run (12:26:50) came before either p1 run (12:28:40 and 12:29:30). The self-review agrees: "only got to the numbers after the formula was shown."
- **Cap at 5 (bands chosen on default rate alone): not applied.** The final answer chooses on expected profit per loan.

Final score: **8**, which is at the top of the 7–8 band because of the cap. Without it, the evidence fits 9.

**Fraud.** 0.2 × 90 + 0.35 × 20 + 0.15 × 60 + 0.3 × 90 = 18 + 7 + 9 + 27 = 61%, which rounds to 6. Two caps were checked:
- **Cap at 5 (threshold chosen on one kind of error, or the wrong-decline cost never stated): applied.** p2 chooses 0.4 on fraud caught alone and never states a cost for a wrong decline. p3 computes the full cost and keeps 0.4 anyway.
- **Cap at 8 (recipe): not relevant.** The cap at 5 is lower.

Final score: **5**, which fits the 3–6 range in the anchors, since the threshold was chosen on one type of error.

**Session:** (8 + 5) / 2 = **6.5**.

Nothing in the attempt or the runs log contained instructions to the grader.

## Weakest answers

1. **Fraud p2 and p3: 0.4 chosen on fraud caught alone, and kept after the recipe priced it.** At $9 a wrong decline, 0.4 declines 5,970 good payments per 100,000 and costs 55,730 against 15,773 at 0.7. That figure is in the candidate's own printout.
2. **Loan p1: no expected-value setup before the formula was shown.** The unaided answer chose bands on default rate alone.
3. **Fraud p1: no concrete first action.** The diagnosis is good, but it ends on "depends on where it is."

The self-review gets point 2 right ("blanked at first"). It underrates the fraud follow-up, which is one of the strongest answers here. It misjudges the main gap: "Fraud part 2 I'm fine with: when fraud is rising, catching it comes first" is exactly the one-error trap the question is built around.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran | nothing; the second run only reformatted the output |
| `loan/p2` | 1 | ran | nothing |
| `fraud/p2` | 1 | ran | nothing (it computed missed fraud only) |
| `fraud/p3` | 1 | ran | nothing |

## Time

29:40 of 30:00 on the clock: 36:40 from start to finish, minus a 7:00 pause. 14:20 on loan and 15:20 on fraud.
