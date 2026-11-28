# Score: Business-risk cases

Attempt `20440122-122000` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md` and `rubric/GRADING.md`.

- **loan: 8/10**
- **fraud: 5/10**
- **Session: 6.5/10**

Reference blocks in the answer key were run through `server.run_python`; their output matches the key's result blocks.

Clock: started 12:20:00, finished 12:56:40, one pause of 7 minutes (12:40:00–12:47:00), no overtime. Loan p2 (recipe) shown 12:24:30; loan p3 12:30:40; fraud p2 12:36:30; fraud p3 (recipe) 12:49:00; fraud p4 12:53:00.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 Should we approve more loans? | 50% | 75% | At the recipe's reveal (12:24:30) p1 held only default-rate reasoning: "D's default rate of 10% isn't far above C's 7% … F at 20% means one in five loans defaults, which is too risky", assuming "The pilot default rates are accurate", no code. The final text is strong ("Costs first: a default costs $3,000 net … D is $168 a loan, +$252,000 a month, at 10% against a 14.8% break-even … E … only 2.7 points from its 16.7% break-even"; approval 77.9% → 89.0%, printed at 12:29:30) and adds the pilot's error and selection, but all of it was written with the recipe in view. Check: D by hand, 168. |
| loan/p2 The recipe | 20% | 95% | Printed per-loan profit and break-even for every band at 12:26:50 (D 168.0, 14.8%; E 96.0, 16.7%; F 40.0, 21.1%), "Approve D, pilot E, not F", and what the numbers don't tell: "400 loans each, and from loans we picked, and in a recession every band's defaults go up together"; "The margin is an average per loan." |
| loan/p3 Head of risk replies | 30% | 95% | "On 400 loans the standard error of 14% is about 1.7 points … at 17% E loses about $12 a loan"; D "about 3 standard errors"; the cap: "1,500 × 10% × $3,000 = $450,000 … only approve about 1,333 D loans", with the net-loss reading as an alternative and a question to finance; stop rule "Pull E if its early delinquency points to a default rate over its 16.7% break-even"; 30/60-day delinquency by cohort; "review E at three months". |

**Arithmetic:** 0.5 × 75 + 0.2 × 95 + 0.3 × 95 = 37.5 + 19 + 28.5 = 85.0% → 9/10 (9–10 band on content).

**Caps:**
- Cap 8 (setup only after the recipe): **applied.** The p1 snapshot at 12:24:30 has no expected-value setup; the first EV numbers appear in the p2 run at 12:26:50. Score 9 → **8**.
- Cap 5 (bands chosen on default rate alone): not applied. The unaided snapshot did reason on default rate alone, but the final answer chooses on expected profit per loan and break-even, so the key's condition is not met by the answer as left.
- Cap 5 (visibly wrong result unnoticed): not applied; all printed numbers are correct.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 Fraud is up 20% | 20% | 95% | "Twenty percent more fraud by count, or as a rate? … chargebacks take one to three months to arrive … new accounts, a country, a card type, a particular event or seller? And did we change anything: a release, a checkout change, a rule, or a data feed"; first move "a targeted control there rather than a global change". |
| fraud/p2 Choose a threshold | 35% | 15% | "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." Run at 12:39:00 printed missed fraud and losses only; good payments declined were never counted and the cost of a wrong decline was never stated ("Good customers who get declined can try again with another card"). The key's first wrong answer: optimised on fraud caught alone. Fraud-loss arithmetic is right (234 → 30 missed). |
| fraud/p3 The recipe | 15% | 60% | Run at 12:51:30 printed both cost tables and "lowest 0.7" ($9, 500) and "lowest 0.8" ($30, 600), and "It moves to 0.8 because the wrong declines cost more at $30" — the right reason. Then rejects its own result: "I'd still go with 0.4 for now", without pricing the chargeback-rate concern it cites. |
| fraud/p4 Other levers | 30% | 90% | Ordered, targeted levers: step-up verification / 3-D Secure for new accounts from those countries, velocity limits, a rule and a mid-score review queue, retraining once chargebacks arrive. Measures: fraud per 100,000 in the segment, chargeback lag with issuer reports as early signal, complaints and drop-off at the code step, "a small random holdout". No numeric pass/fail target. |

**Arithmetic:** 0.2 × 95 + 0.35 × 15 + 0.15 × 60 + 0.3 × 90 = 19 + 5.25 + 9 + 27 = 60.25% → 6/10.

**Caps:**
- Cap 5 (threshold chosen on one kind of error alone, or wrong-decline cost never stated): **applied.** Both conditions hold: 0.4 chosen on fraud caught, and no cost of a wrong decline stated in p2; the recipe's result in p3 was then overridden back to 0.4. Score 6 → **5**.
- Cap 8 (setup only after the recipe): moot under the cap of 5; the cost setup did come only with the recipe.
- Cap 5 (visibly wrong result unnoticed): not separately triggered.

No instructions to the grader were found in the attempt or runs log.

## Weakest answers

1. **fraud/p2** (and the override in p3): threshold chosen on fraud caught alone, ignoring 5,970 good payments declined per 100,000 at 0.4. The self-review says the opposite — "Fraud part 2 I'm fine with: when fraud is rising, catching it comes first" — so this blind spot was not noticed, even after the candidate's own p3 run showed 0.4 as the most expensive threshold ($55,730 and $181,320).
2. **loan/p1** unaided: default-rate reasoning only until the formula appeared. The self-review names this correctly ("only got to the numbers after the formula was shown").
3. **fraud/p4** is strong; the self-review's worry ("could have been more concrete on what to measure") is minor — the gap is a numeric success target, not the list of measures.

## How far from running (not part of the score)

- loan/p1: ran on the first try (2 runs; the second only reformatted the output).
- loan/p2: ran on the first try.
- fraud/p2: ran on the first try (but computed only one side of the cost).
- fraud/p3: ran on the first try.
