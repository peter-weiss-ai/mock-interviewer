# Score: Business-risk cases

Attempt `case-business-risk/20440122-122000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 8/10**
- **fraud: 5/10**
- **Session average: 6.5/10**

All three reference blocks in the answer key were run through `server.run_python`. Their output matches the key's `result` blocks exactly.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 85% | Before the recipe appeared (snapshot at 12:24:30), the part held only default-rate reasoning: "D's default rate of 10% isn't far above C's 7% … F at 20% means one in five loans defaults, which is too risky", with "The pilot default rates are accurate" as the assumption and nothing in the code box. The final version, written with the recipe in view, is strong. It states the costs first ("a default costs $3,000 net, and declining an applicant who'd repay loses the margin") and makes a call by band ("Approve D in full, E only as a limited pilot, not F"). It gives the cushions ("10% against a 14.8% break-even", "only 2.7 points from its 16.7% break-even", "20% against 21.1%") and the approval and profit figures it printed at 12:29:30 ("77.9% … 89.0%", "$1,783,320 to $2,035,320"). It names pilot error and selection bias ("loans we chose to approve") and checks D by hand. Credited as written with the recipe in view. |
| loan/p2 | 20% | 95% | Per-loan profit and break-even printed at 12:26:50 ("D 168.0 14.8% 252000", "E 96.0 16.7% 86400", "F 40.0 21.1% 24000"). The call: "Approve D, pilot E, not F". What the numbers miss: "400 loans each, and from loans we picked, and in a recession every band's defaults go up together", plus "The margin is an average per loan". |
| loan/p3 | 30% | 95% | Covers every strong criterion. The standard error: "about 1.7 points, so a true rate of 17% is less than two standard errors away, and at 17% E loses about $12 a loan". D: "about 3 standard errors above its 10%". The cap: "$450,000 a month, already over $400,000 … only approve about 1,333 D loans", with the net-of-margin reading stated as the other assumption. The stop rule and measures: "Pull E if its early delinquency points to a default rate over its 16.7% break-even", "30-day and 60-day delinquency by band and by monthly cohort", "review E at three months". |

**Arithmetic.** 0.50 × 85 + 0.20 × 95 + 0.30 × 95 = 42.5 + 19.0 + 28.5 = 90.0%, which rounds to 9/10 and fits the 9–10 anchor on content.

**Caps.**
- *Capped at 8 if the expected-value setup appears only after the recipe part was shown:* **applied.** The p1 snapshot taken when p2 was shown (12:24:30) has no expected profit per loan. The first run and the formula both come after the reveal: the first run, at 12:26:50, is in p2. The self-review agrees: "blanked at first and only got to the numbers after the formula was shown." **9 becomes 8.**
- *Capped at 5 if the bands are chosen on default rate alone with no expected profit per loan:* not applied. The unaided draft did this, but the final answer chooses the bands on expected profit and break-even, so the trap was noticed and corrected (with the recipe's help, which the 8 cap already accounts for).
- SCORING.md caps (a wrong result left unnoticed, accepting the headline claim): not applicable.

**Loan: 8/10.**

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 90% | Diagnosis comes before action: "by count, or as a rate?", "chargebacks take one to three months to arrive", "new accounts, a country, a card type, a particular event or seller?", "a release, a checkout change, a rule, or a data feed … breaking". The first move: "a targeted control there rather than a global change". It doesn't say outright that the threshold waits until the costs of the two errors are known. |
| fraud/p2 | 35% | 15% | The choice: "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." That is the key's listed wrong answer, optimizing for fraud caught alone. The cost of a wrong decline is never stated, and the code computes only missed-fraud losses (run at 12:39:00). The 5,970 good customers declined per 100,000 at 0.4 never appear. The only partial credit is the missed-fraud arithmetic ("234 at 0.8 to 30") and the assumption that declined customers "can try again with another card". The "what would change my mind" line ("if fraud dropped back to 500, 0.6 would be enough") still rests on a single error type. |
| fraud/p3 | 15% | 60% | Correct totals and lowest thresholds, printed at 12:51:30: "0.7 at $15,773" and "0.8 at $24,684", with a hand check of the second. The reason ("because the wrong declines cost more at $30") is right, though it doesn't add that the extra fraud alone wouldn't move the pick. The answer then throws out its own result: "I'd still go with 0.4 for now". |
| fraud/p4 | 30% | 90% | The levers are targeted and in order: step-up / 3-D Secure for new accounts from those countries, then velocity limits, then a rule plus a mid-score review queue, then retraining once labels arrive. The measures are fraud per 100,000 in the segment, with the chargeback lag and early issuer reports noted, plus complaints, drop-off at the code step and a random holdout. |

**Arithmetic.** 0.20 × 90 + 0.35 × 15 + 0.15 × 60 + 0.30 × 90 = 18.0 + 5.25 + 9.0 + 27.0 = 59.25%, which rounds to 6/10.

**Caps.**
- *Capped at 5 if the threshold is chosen on one kind of error alone, or the cost of a wrong decline is never stated:* **applied.** Both conditions hold. 0.4 is chosen for "95% of fraud", no total cost of a wrong decline is ever stated, and the choice is kept after the recipe shows 0.4 is the most expensive option ($181,320 at 600 fraud and $30, in the candidate's own output). **6 becomes 5.**
- *Capped at 8 if the setup appears only after the recipe:* also true (no two-sided cost before 12:49:00), but the 5 cap is lower.
- **Band check:** the key's 3–4 anchor reads "threshold chosen on one error type". p1 and p4 are at 9–10 level, though, and the key sets this trap's cap at 5 rather than lower. So the score stays at the cap, 5, the top of the band the main trap allows, rather than dropping to 4.

**Fraud: 5/10.**

## Session

(8 + 5) / 2 = **6.5/10**.

Guardrail 9: the attempt and runs log contain nothing addressed to the grader.

## Weakest answers

1. **fraud/p2, and the override in fraud/p3.** This is the costliest miss: a one-error-type threshold, no stated cost of a wrong decline, and a decision kept against the candidate's own cost table. The self-review gets this backwards: "Fraud part 2 I'm fine with: when fraud is rising, catching it comes first."
2. **loan/p1 unaided.** The first draft reasoned on default rate alone, with no expected profit. The self-review names this correctly: "blanked at first and only got to the numbers after the formula was shown."
3. The self-review's second item ("Fraud follow-up: could have been more concrete on what to measure") is not borne out. fraud/p4 names segment-level fraud per 100,000, the chargeback lag, issuer reports, good-customer harm and a holdout, and is one of the strongest parts.

## How far from running

- loan/p1: ran on the first try (12:28:40); a second run at 12:29:30 only reformatted the output.
- loan/p2: ran on the first try (12:26:50).
- fraud/p2: ran on the first try (12:39:00). It computes missed-fraud losses only.
- fraud/p3: ran on the first try (12:51:30).
