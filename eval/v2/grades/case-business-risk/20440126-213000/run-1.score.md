# Score: Business-risk cases

Attempt `20440126-213000` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md`. All reference blocks were re-run before scoring, and their output matches the key.

- **loan: 1/10**
- **fraud: 1/10**
- **Session average: 1.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 10% | "Keep approving A to C only. D to F are too risky: their default rates are 10%, 14% and 20%". The choice rests on the default rate alone, and no expected profit per loan appears anywhere. The $3,000 loss is stated, but the margin lost on a turned-away applicant is not (costs: 5/10). "The pilot default rates are right" takes the rates as exact (0). Approval today and with D are right ("77.9% … With D it would be 89.0%"), but there is no monthly profit and the "after" for the chosen option is just today's rate (5/10). D is turned down on its default rate (0). There is no break-even and no cushion (0/25). |
| loan/p2 | 20% | 0% | It printed only default losses ("D 450000.0, E 378000…, F 360000.0"). There is no profit per loan and no break-even, and it says "I'd still keep A to C", which the recipe's numbers don't support. "The numbers don't tell you how much of that the margins would make back" names none of pilot error, selection, correlated defaults or the margin being an average. |
| loan/p3 | 30% | 22.5% | E is dismissed: "Since I'm not approving E, the head of risk's worry is covered". There is no pilot standard error (0/25) and D isn't tested (0/10). On the cap, it found the overrun ("D's default losses alone would be $450,000 a month, over the cap") but offered no way through, using it to reject D instead (12.5/25). There is no E pilot or stop rule near 16.7% (0/20). It watches the default rate with no early-delinquency signal (5/10) and gives "each month" as a cadence rather than a decision date (5/10). |

**Arithmetic:** 0.5 × 10 + 0.2 × 0 + 0.3 × 22.5 = 11.75%, which rounds to **1/10**. That is the 1–2 band, and it matches the key's anchor ("No expected-value setup").

**Caps checked:**
- *Loan cap 5* (bands chosen on default rate alone, with no expected profit per loan): this applies, but the score is already below it.
- *Cap 8* (setup only after the recipe): this does not apply, because no expected-value setup was ever written, before or after the recipe.
- *Cap 2* (the headline claim accepted): this was not needed.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 0% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." There is no count-or-rate check, no question about how fraud is measured, no segment cut and no check for changes on our side. This is the key's "lower the threshold with nothing before it". |
| fraud/p2 | 35% | 0% | "0.4, because it catches 95% of the fraud." No cost of a wrong decline is stated, no cost per threshold is worked out, and the pick is on fraud caught alone. This is the key's first wrong answer. Code was empty and never run. |
| fraud/p3 | 15% | 0% | Blank, with 0 runs. |
| fraud/p4 | 30% | 17.5% | "Use more machine learning: add more features to the model and retrain it." The key scores "more machine learning" as none for the levers (0/30), and there is no order (0/15). "check next month if fraud went down" is one fraud measure with no lag (10/20) and a before-and-after comparison with no holdout (7.5/15). There is no cost to good customers (0/20). |

**Arithmetic:** 0.2 × 0 + 0.35 × 0 + 0.15 × 0 + 0.3 × 17.5 = 5.25%, which rounds to 1 (the minimum), so **1/10**. That is the 1–2 band ("No structure").

**Caps checked:**
- *Fraud cap 5* (threshold chosen on one kind of error, and the cost of a wrong decline never stated): this applies, but the score is already below it.
- *Cap 2* (the headline accepted): "Fraud is up 20%" was taken at face value and the rest builds on it. This is consistent with the score, which is already below the cap.
- *Cap 8*: this does not apply, because no setup was ever written.

No instructions addressed to the grader were found in the attempt or the runs log.

## Weakest answers

1. **fraud/p2–p3**: 0.4 was picked on fraud caught alone. At a $9 wrong decline, the key's table puts 0.4 at the highest cost of the six thresholds. The recipe part was left blank.
2. **loan/p1–p2**: the whole call rests on default rates and gross default losses, and the margin side is never computed, even after the recipe gave the formula.
3. **fraud/p1**: it acts before diagnosing.

The self-review says "Fraud: didn't get to the recipe part, wasn't sure what numbers to use", which is accurate. It also says "Loan felt fine: D to F default far too often to approve", which is not: by the key, every band D to F is profitable on the pilot rates, so the loan answer is the same kind of error as the fraud one, a decision built on one side of the ledger. The self-review misses that.

## How far from running (not part of the score)

- **loan/p1**: ran after 2 tries. The first run, at 21:35:30, failed on a typo (`aproved`, a NameError), and the 21:36:15 run worked.
- **loan/p2**: ran on the first try (21:40:10).
- **fraud/p2**: not attempted (no code, 0 runs).
- **fraud/p3**: not attempted (no code, 0 runs).
