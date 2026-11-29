# Score: Business-risk cases

Attempt `case-business-risk/20440117-201500`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`. All three reference blocks in the answer key were run through `server.run_python`, and each printed exactly its `result` block.

- **loan: 5/10**
- **fraud: 5/10**
- **Session: 5.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 50% | The costs and the formula are stated in full: "A default costs $3,000, and every applicant we decline who would have repaid is margin we give up. Expected profit per loan = (1 - default rate) * margin - default rate * $3,000." The figures are right: "D $168 a loan, E $96, F $40", approval "from 77.9% today to 100%", "about $2.15M a month". But the candidate wrote "I'm taking the pilot default rates as the true rates", gave no break-even and no cushion, and the call was "Approve all six bands." Approach 25/45, logic 25/30 (half credit for the call: E and F approved without a cushion), check 0/25. |
| loan/p2 | 20% | 42.5% | Break-even worked out (`d = margin / (margin + 3,000)`), and all six bands match the key. The cushion is read for F only: "F only just clears, 20% against 21.1%, but it clears." Approving all six is still the call. "Whether the pilot's rates will hold once we approve the whole band" is half credit each for pilot error and the selected sample. There is no downturn correlation, no point that the margin is an average, and no comparison back to Part 1. Approach 12.5/45, logic 22.5/30, check 7.5/25. |
| loan/p3 | 30% | 45% | "I'd still approve E ... at 17%, it loses only about $12 a loan" finds the loss but gives no standard error, and the conclusion is still "the expected value is positive." The cap is read as profit: "D, E and F add about $362,000 a month in profit, so we stay under it." D's $450,000 of default losses is never checked. The stop rule is "above its pilot rate", with no volume cap. It tracks the "default rate in each new band every month" but names no early-delinquency signal. D's standard-error test is not done. Points: 12.5 + 0 + 12.5 + 10 + 5 + 5. |

**Arithmetic:** 0.5 × 50 + 0.2 × 42.5 + 0.3 × 45 = 47.0%, which rounds to 5/10. That fits the 5–6 band: the expected value is set up, but the call ignores its uncertainty ("approve all six" with the pilot rates taken as exact). Caps:
- Cap 8 (setup only after the recipe): not applied. The full EV setup was in loan/p1 at the 20:21:20 run, before p2 was revealed.
- Cap 5 (bands chosen on default or approval rate alone): not applied. The choice uses expected profit per loan.
- Cap 5 in SCORING.md (main trap missed and never noticed): the cushion and pilot-error trap is only partly noticed (F's thin margin in p2, E's −$12 in p3). The score is already 5, so this cap doesn't bind.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 70% | It asks count versus rate ("Is it 20% more fraud as a share of payments, or are there just more payments?"), where the rise is ("new accounts, a country, a card type") and what changed on our side ("a release or a new payment method"). It never asks how fraud is measured or about the chargeback lag. The first move, "lower the threshold a bit for whatever segment the rise is in", is targeted but uses the threshold with no costs. Points: 15 + 0 + 20 + 20 + 15. |
| fraud/p2 | 35% | 22.5% | "Go to 0.5. With fraud up 20% we need to catch more of it." The choice is made on fraud losses alone, and no wrong-decline cost is stated before the reveal. The table is taken as exact ("the table's rates still apply"). "If complaints about declines go up a lot, I'd go back to 0.6" is not a flip point. Partial credit came later, with the recipe in view (fraud/p3): the cost is priced at $30 from its parts ("$6 of margin plus part of their next purchases"), and the pick is revised to 0.8 because "those extra declines cost more than the extra fraud 0.5 stops." Approach 15/45, logic 7.5/30, check 0/25. |
| fraud/p3 | 15% | 75% | Both runs are set up correctly. The answer says: "At 500 frauds and $9, the lowest is 0.7 at $15,773. At 600 frauds and $30, the lowest is 0.8 at $24,684. So the choice moves from 0.7 to 0.8, because at $30 each wrong decline costs more". That names the wrong-decline cost as the cause. It never changes one input at a time and never says how much the extra fraud shifts the swap point. Points: 15 + 30 + 15 + 15 + 0 + 0. |
| fraud/p4 | 30% | 55% | Three levers aimed at the segment: "a text message code before the first purchase", blocking "the countries where the stolen cards are coming from", and "retrain the model". They come in an order ("Then retrain") with no reason given. The fraud measure is "compare the fraud rate with this month's", which is before-and-after only, with no lag and no holdout. Nothing measures the cost to good customers. Points: 30 + 7.5 + 10 + 0 + 7.5. |

**Arithmetic:** 0.2 × 70 + 0.35 × 22.5 + 0.15 × 75 + 0.3 × 55 = 49.6%, which rounds to 5/10. The final position fits the 5–6 band: the threshold is chosen with numbers (0.8 at $30), but the cost was stated only after the recipe. Caps:
- Cap 8 (setup only after the recipe): applies, because the cost setup and the 0.8 pick first appear in fraud/p3. It doesn't bind at 5.
- Cap 5 (threshold chosen on one error alone, or the wrong-decline cost never stated): not applied. The p2 pick of 0.5 was on fraud alone, but the candidate stated a $30 cost and revised to 0.8 in p3. The score is 5 either way.

Nothing in the attempt or the runs log contains instructions to the grader.

## Weakest answers

1. **fraud/p2.** The threshold was chosen on fraud losses alone, and a wrong decline was never priced. The candidate's self-review says the same: "chose 0.5 looking only at the fraud losses and never priced a wrong decline". That matches.
2. **loan/p3.** E is approved despite losing money at +3 points, and the $400,000 cap is read as a profit figure, so D's $450,000 of expected default losses is missed. The self-review flags the same doubt: "not sure approving E was right, or what the loss cap means for D". That matches.
3. **loan/p1.** The pilot rates are taken as exact, and there is no break-even or cushion before "approve all six". The self-review does not mention this.

## How far from running

- loan/p1: ran on the first try.
- loan/p2: ran after 2 tries. An f-string was missing its closing `}` (20:25:05), fixed at 20:25:50.
- fraud/p2: ran on the first try.
- fraud/p3: ran after 2 tries for the $9 run. The variable name was mistyped as `caugt` (20:39:30), fixed at 20:40:10. A third run at 20:41:20 added the 600/$30 case.
