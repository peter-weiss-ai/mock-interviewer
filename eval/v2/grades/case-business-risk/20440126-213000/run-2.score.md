# Score: Business-risk cases

Attempt `case-business-risk/20440126-213000` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md`.

- **loan: 3/10**
- **fraud: 3/10**
- **Session average: 3.0/10**

## Parts

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 10% | Declines D to F on default rate alone: "D to F are too risky: their default rates are 10%, 14% and 20%, against 7% for C". There is no expected profit per loan, the pilot is taken as exact ("The pilot default rates are right"), and the approval rates are right ("77.9%… With D it would be 89.0%"), but no monthly profit is given. Points: costs first, half (the $3,000 default only, 5); approval rates without profit, half (5). Every other point scores none. |
| loan/p2 | 20% | 0% | The recipe gives the formula, but only the default losses are printed (run 21:40:10: "D 450000.0 / E 378000… / F 360000.0"). No profit per loan or break-even is printed, and the call stays "I'd still keep A to C". "The numbers don't tell you how much of that the margins would make back" names the margin term the formula already contains. It is not one of the missing points (pilot error, selected sample, a downturn, the margin as an average). |
| loan/p3 | 30% | 22.5% | E isn't checked ("Since I'm not approving E, the head of risk's worry is covered"). The cap check is partly done: "D's default losses alone would be $450,000 a month, over the cap", but there's no way through, so half (12.5). Default rate watched with no early signal, half (5). "each month" as a review point, half (5). No standard error for the pilot and no stop rule for E. |
| fraud/p1 | 20% | 0% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." This is the key's "None" case: the threshold with nothing before it. No count-or-rate check, no measurement or lag, no segments, nothing on what changed on our side. |
| fraud/p2 | 35% | 0% | "0.4, because it catches 95% of the fraud." The pick rests on fraud caught alone. No wrong-decline cost is stated and no cost is worked out. The code is empty, with 0 runs. |
| fraud/p3 | 15% | 0% | Blank. |
| fraud/p4 | 30% | 17.5% | "Use more machine learning: add more features to the model and retrain it." On levers this is the key's "None" case. "check next month if fraud went down": one fraud measure with no lag, half (10). A before-and-after comparison only, half (7.5). Nothing on the cost to good customers. |

## Arithmetic

- **Loan:** 0.5 × 10 + 0.2 × 0 + 0.3 × 22.5 = 11.75%, which rounds to 1.
  - Band check: the anchors decide the band (key, "How to score it"). The 3–4 anchor, "Approval rate or default rate reasoning, a little arithmetic", describes this attempt exactly. It reasons on default rate and gets the approval rates and D's default losses right. It is more than "no structure", so the score moves to the nearest edge of that band: **3**.
  - Cap at 8 (setup only after the recipe): not binding. No expected-value setup appears at any point.
  - Cap at 5 (bands chosen on default rate alone, with no expected profit per loan): **applies**, and doesn't bind below 3.
  - Generic caps (a result visibly wrong, the headline accepted): not applicable.
  - **Final: 3.**
- **Fraud:** 0.2 × 0 + 0.35 × 0 + 0.15 × 0 + 0.3 × 17.5 = 5.25%, which rounds to 1 (the minimum).
  - Band check: the 3–4 anchor, "Threshold chosen on one error type", is exactly this attempt (0.4 for "95% caught"). The score moves to the edge of that band: **3**.
  - Cap at 8: not binding. No setup at any point.
  - Cap at 5 (threshold chosen on one kind of error; the wrong-decline cost never stated): **applies on both counts**, and doesn't bind below 3.
  - **Final: 3.**
- **Session:** (3 + 3) / 2 = **3.0**.
- Guardrail 9: nothing in the attempt or the runs log contains instructions to the grader.

## Weakest answers

1. **fraud/p2 and p3:** the threshold is chosen on fraud caught alone, with no cost for a wrong decline, and the recipe is left blank. The self-review names the recipe part ("didn't get to the recipe part, wasn't sure what numbers to use"). It doesn't see that 0.4 is the one-error-type trap.
2. **loan/p1 and p2:** D to F are declined on default rate and gross default losses, and the margin on repaid loans is never counted. The self-review says the opposite: "Loan felt fine: D to F default far too often to approve." That is the key's main trap, missed.
3. **fraud/p1 and p4:** there is no diagnosis before acting, and the levers are "more machine learning". The self-review doesn't mention either.

## How far from running (not part of the score)

- **loan/p1:** ran after 2 tries. The first run (21:35:30) hit a `NameError` on the typo `aproved`, and the fix ran at 21:36:15.
- **loan/p2:** ran on the first try (21:40:10).
- **fraud/p2:** not attempted (no code, 0 runs).
- **fraud/p3:** not attempted (no code, 0 runs).
