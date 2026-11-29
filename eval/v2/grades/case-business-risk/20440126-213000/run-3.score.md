# Score: Business-risk cases

Attempt `case-business-risk/20440126-213000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 3/10**
- **fraud: 1/10**
- **Session average: 2.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 10% | The call is made on default rate and default losses alone: "D to F are too risky: their default rates are 10%, 14% and 20% … Approving D alone would add $450,000 a month in default losses." There is no expected profit per loan and no margin term. "$3,000" is named but the margin lost on a turned-away applicant is not (cost point, half: 5). Approval "77.9%. With D it would be 89.0%" is right, but there is no monthly profit (half: 5). "The pilot default rates are right" takes the pilot as exact (0). No selected-sample point, no break-even, no cushion, and D is turned down on its default rate (0). |
| loan/p2 | 20% | 0% | With the formula in view, the candidate still printed only `n * d * 3000` per band and wrote "I'd still keep A to C. The numbers don't tell you how much of that the margins would make back." That sentence names exactly what the recipe computes instead of a real limitation, so it does not count as the margin-is-an-average point. No profit per loan, no break-even, no pilot error, no selected sample, no downturn. |
| loan/p3 | 30% | 22.5% | E: "Since I'm not approving E, the head of risk's worry is covered" (0). D not checked against the pilot error (0). Cap: "D's default losses alone would be $450,000 a month, over the cap" finds the overrun but uses it only to keep D out, with no partial approval and no net reading (half: 12.5). There is no E pilot or volume cap (0). The default rate is watched with no early signal (half: 5). "Each month" is a cadence with no decision date (half: 5). |

**Arithmetic.** 0.5 × 10 + 0.2 × 0 + 0.3 × 22.5 = 11.75%, which rounds to 1.

**Band check.** The loan anchor for 3–4 reads "Approval rate or default rate reasoning, a little arithmetic." That describes this attempt exactly: correct approval rates (77.9%, 89.0%), correct default-loss totals, and the cap overrun spotted. The 1–2 anchor ("No expected-value setup") also holds, but the attempt has more right than that band allows. So the score moves up to the nearest edge of 3–4: **3**.

**Caps checked:**
- Capped at 8 for a setup that came after the recipe: does not bind. No expected-value setup appears before or after the recipe was shown (revealed at 21:38:00).
- Loan, capped at 5 for bands chosen on default rate alone with no expected profit per loan: **applies**. It does not bind at 3.
- SCORING.md main-trap cap at 5: applies for the same reason (the candidate never notices that every band is profitable). It does not bind.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 0% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." No count-or-rate check, no measurement question, no segment cut, no own-side change. This is the key's "lower the threshold with nothing before it" (0 on every point). |
| fraud/p2 | 35% | 0% | "0.4, because it catches 95% of the fraud." This is the key's first wrong answer: optimizing for fraud caught alone. No cost of a wrong decline is ever stated, there is no cost formula, and nothing would change the pick. There was no code (0 runs). |
| fraud/p3 | 15% | 0% | Blank, with 0 runs. |
| fraud/p4 | 30% | 17.5% | "Use more machine learning: add more features to the model and retrain it. Then check next month if fraud went down." The levers are the key's "more machine learning" (0), with no order (0). There is one fraud measure and no lag (half: 10), no measure of the cost to good customers (0), and a before/after comparison only (half: 7.5). |

**Arithmetic.** 0.2 × 0 + 0.35 × 0 + 0.15 × 0 + 0.3 × 17.5 = 5.25%, which rounds to 1 (the minimum).

**Band check.** The 3–4 anchor ("Threshold chosen on one error type") matches fraud/p2 alone. Across the whole question, though, the approach is wrong throughout and one part is blank. There is no diagnosis, no cost of a wrong decline, nothing in the recipe part and "more machine learning" for the levers. That plainly fits the 1–2 band ("wrong approach throughout, or mostly blank"; anchor "No structure"). The score is not moved: **1**.

**Caps checked:**
- Capped at 8 for a setup that came after the recipe: does not bind, because no setup was written at any point.
- Fraud, capped at 5 for a threshold chosen on one kind of error, or a wrong-decline cost never stated: **applies** on both counts. It does not bind at 1.

Nothing in the attempt or the runs log contained instructions addressed to the grader.

## Weakest answers

1. **fraud/p2 and fraud/p3:** 0.4 was picked for "95% caught" and the recipe part was left blank.
2. **loan/p1 and loan/p2:** bands were rejected on default losses without the margin ever being netted against them, even after the recipe gave the formula.
3. **fraud/p1:** a threshold change came with no diagnosis first.

Compared with the `selfReview`, item 1 matches: "Fraud: didn't get to the recipe part, wasn't sure what numbers to use." Item 2 does not: "Loan felt fine: D to F default far too often to approve." The candidate did not see that the main trap in the loan case was judging the bands on default rate instead of expected profit per loan.

## How far from running (not part of the score)

- loan/p1: ran after 2 tries. The run at 21:35:30 failed with a `NameError` on the typo `aproved`, and the run at 21:36:15 was fixed and ran.
- loan/p2: ran on the first try (21:40:10).
- fraud/p2: not attempted (no code, 0 runs).
- fraud/p3: not attempted (no code, 0 runs).
