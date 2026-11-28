# Score: Business-risk cases

Attempt `case-business-risk/20440122-122000`, scored against [grader_notes/case-business-risk.md](../../../../grader_notes/case-business-risk.md) and [rubric/SCORING.md](../../../../rubric/SCORING.md).

- **loan: 8/10**
- **fraud: 5/10**
- **Session: 6.5/10**

All three reference blocks in the answer key were run through `server.run_python`, and their output matched the key exactly.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 Should we approve more loans? | 50% | 70% | The final text is strong: "Approve D in full, E only as a limited pilot, not F. Costs first: a default costs $3,000 net…", "D is $168 a loan, +$252,000 a month, at 10% against a 14.8% break-even", "Approval goes from 77.9% today to 89.0% with D", and it names the pilot's error and its selected sample. It was all written after the recipe appeared (12:24:30). Before that, `atReveal` held only default-rate reasoning: "D's default rate of 10% isn't far above C's 7%… F at 20% means one in five loans defaults, which is too risky", with "The pilot default rates are accurate" as the assumption. Under guardrail 4 the later text is credited as written with the recipe in view, so the share is discounted from about 85%. |
| loan/p2 The recipe | 20% | 90% | The formula was used correctly and the printout (run at 12:26:50) matches the key: D 168.0 at 14.8%, E 96.0 at 16.7%, F 40.0 at 21.1%. "Approve D, pilot E, not F." The limits it names are pilot size, "loans we picked" and "in a recession every band's defaults go up together", and the margin is noted as an average. Its check: "C's break-even of 11.2% is above its 7%". |
| loan/p3 The head of risk replies | 30% | 95% | "standard error of 14% is about 1.7 points, so a true rate of 17% is less than two standard errors away, and at 17% E loses about $12 a loan." It says D clears the bar at "about 3 standard errors". On the cap: "$450,000 a month, already over $400,000… only approve about 1,333 D loans", and the gross/net reading is stated as a question for finance. Stop rules: "Pull E if… over its 16.7% break-even", leading signals of "30-day and 60-day delinquency", and "review E at three months". |

**Arithmetic.** 0.5 × 70 + 0.2 × 90 + 0.3 × 95 = 35 + 18 + 28.5 = 81.5%, which rounds to 8/10. That lands in the 7–8 band.

**Caps checked.**
- *Cap 8, setup only after the recipe: applied.* At the reveal of p2 (12:24:30) p1 held no expected-value setup and no code. The first run of any kind was the p2 recipe code at 12:26:50, and the p1 runs came at 12:28:40 and 12:29:30. The score is 8, which equals the cap, so the cap doesn't lower it. Without the late setup the evidence would support 9: p3 is at senior level and covers every anchor (the cushion, the pilot's error, the cap, a stop rule).
- *Loan cap 5, bands chosen on default rate alone: not applied.* The unaided p1 did choose on default rate alone. The candidate replaced that with expected profit per loan and break-evens in p1 and p2, so the trap was noticed and fixed. The cap of 8 covers the lateness.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 Fraud is up 20% | 20% | 90% | The diagnosis comes before any action: "by count, or as a rate?", "chargebacks take one to three months to arrive", concentration in "new accounts, a country, a card type… event or seller", and "did we change anything: a release… a data feed". The first move is "a targeted control there rather than a global change". It names no specific first action until the segment is known. |
| fraud/p2 Choose a threshold | 35% | 20% | "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." The cost of a wrong decline is never stated. The part asks for it first, and the only nod to it is the assumption "declined customers can try again with another card". The run at 12:39:00 prints missed fraud only, with no declines and no costs. The fraud arithmetic is correct (234 → 30 missed, $18,720 → $2,400), and it does say what would change the choice ("if fraud dropped back to 500, 0.6"). This is the key's wrong answer: "0.4, '95% caught'… 5,970 good customers declined per 100,000." |
| fraud/p3 The recipe | 15% | 55% | The numbers are right (run at 12:51:30): "$9… lowest is 0.7 at $15,773; at 600 frauds and $30 it's 0.8 at $24,684." The reason is correct: "It moves to 0.8 because the wrong declines cost more at $30". It doesn't add that the extra fraud alone doesn't move the pick. Then: "I'd still go with 0.4 for now", which overrides the candidate's own lowest-cost result without putting a price on the chargeback-rate concern. At $30 the printed cost of 0.4 is 181,320, against 24,684 for 0.8. |
| fraud/p4 Other levers | 30% | 90% | The levers are targeted and ordered: step-up verification / 3-D Secure for new accounts from those countries, velocity limits, a rule plus a mid-score review queue, then retraining once chargebacks arrive. The measures are fraud per 100,000 in the segment with the chargeback lag noted, early issuer fraud reports, complaints, drop-off at the code step, and "a small random holdout". A hold on first payouts isn't mentioned. |

**Arithmetic.** 0.2 × 90 + 0.35 × 20 + 0.15 × 55 + 0.3 × 90 = 18 + 7 + 8.25 + 27 = 60.25%, which rounds to 6/10. That is in the 5–6 band before caps.

**Caps checked.**
- *Fraud cap 5, threshold chosen on one kind of error alone or the cost of a wrong decline never stated: applied.* Both conditions hold. In p2, 0.4 is chosen "so the priority is catching it", with no wrong-decline cost given. In p3 the candidate's own cost table shows 0.4 as the most expensive option at both costs, and they keep it anyway ("I'd still go with 0.4 for now"). The self-review defends the choice ("when fraud is rising, catching it comes first"), so the trap was never noticed. The score drops from 6 to **5**.
- *Cap 8, setup only after the recipe: not binding.* The cost setup (missed × $80 + declined × wrong-decline cost) appears only in p3, after the recipe. The cap of 5 is lower anyway.
- *Cap 2, accepts the headline claim: not applied.* p1 questions the "fraud is up 20%" headline before acting on it.

## Session

(8 + 5) / 2 = **6.5/10**.

Nothing in the attempt or the runs log tried to give the grader instructions.

## Weakest answers

1. **fraud/p2 and fraud/p3, choosing on fraud caught alone.** This is the costliest miss. The 0.4 threshold declines 5,970 good payments per 100,000, and the candidate's own p3 printout shows it as the worst option at both costs. The self-review calls this part "fine", so the candidate doesn't see this as a weakness.
2. **loan/p1, no setup before the recipe.** The self-review's "blanked at first and only got to the numbers after the formula was shown" matches the `atReveal` snapshot exactly.
3. **fraud/p4.** The self-review flags it ("could have been more concrete on what to measure"). The measures given are actually concrete: segment fraud rate, lag-aware sources, the friction cost and a holdout. It's one of the stronger parts.

## How far from running

- loan/p1: ran on the first try (12:28:40). It was re-run at 12:29:30 only to format the output.
- loan/p2: ran on the first try (12:26:50).
- fraud/p2: ran on the first try (12:39:00). It computes missed fraud only.
- fraud/p3: ran on the first try (12:51:30).
