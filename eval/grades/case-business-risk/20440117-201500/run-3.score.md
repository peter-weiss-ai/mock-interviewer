# Score: Business-risk cases

Attempt `20440117-201500` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md` (reference blocks run through `server.run_python`; all three matched their result blocks).

- **loan: 5/10**
- **fraud: 5/10**
- **Session average: 5.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 60% | EV setup written before the recipe appeared (atReveal 20:23:10): "A default costs $3,000 … Expected profit per loan = (1 - default rate) * margin - default rate * $3,000"; correct numbers printed (D 168, E 96, F 40; approval 0.779 → 1.0; profit 2145720). Hand check of F traced. But the call is "Approve all six bands" with no look at the cushion, and the pilot's error is assumed away: "I'm taking the pilot default rates as the true rates for D to F." |
| loan/p2 | 20% | 65% | Break-evens printed correctly (D 14.8%, E 16.7%, F 21.1%). Notices "F only just clears, 20% against 21.1%, but it clears" and still approves all six. One limit named: "whether the pilot's rates will hold once we approve the whole band"; selection, correlated defaults and the average margin not mentioned. |
| loan/p3 | 30% | 20% | "I'd still approve E … the expected value is positive" (the key's weak answer); no standard error of the 400-loan pilot. The cap is misread: "D, E and F add about $362,000 a month in profit, so we stay under it" compares profit to a loss cap, missing that D's default losses alone are $450,000. Stop rule is vague ("above its pilot rate"), not tied to break-even, no leading indicator (delinquency) and no date. |

**Arithmetic:** 0.5 × 60 + 0.2 × 65 + 0.3 × 20 = 49.0% → 4.9 → rounds to **5**. Band 5–6 ("expected value set up, but the call ignores its uncertainty") fits the evidence; no move.

**Caps checked:**
- Cap 8 (setup only after the recipe): not applied; the EV formula and per-band numbers are in loan/p1's atReveal snapshot and the 20:21:20 run, before the recipe.
- Loan cap 5 (bands chosen on default or approval rate alone): not applied; bands chosen on expected profit per loan.
- Cap 5 (main trap missed and never noticed): the uncertainty trap was half-noticed in p2 ("whether the pilot's rates will hold"), so not strictly applied; it would not bind at 5 anyway.
- Cap 5 (visibly wrong result), cap 2 (headline accepted): not applicable.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 70% | Checks before acting: "Is it 20% more fraud as a share of payments, or are there just more payments? Where is it: new accounts, a country, a card type? Did we change anything, like a release or a new payment method?" First move aimed at the segment. Missing how fraud is measured (chargeback lag, attempts vs dollars) and a broken data feed. |
| fraud/p2 | 35% | 15% | "Go to 0.5. With fraud up 20% we need to catch more of it … It only declines 3.2% of good payments." Chosen on fraud losses alone; the wrong-decline cost the part asked for is never stated in this part (atReveal at 20:38:00 is unchanged). Numbers printed correctly for missed fraud and good declined. "What would change it: if complaints about declines go up a lot" is a weak, unpriced trigger. |
| fraud/p3 | 15% | 85% | Correct costs (0.7 at $15,773 at $9/500; 0.8 at $24,684 at $30/600), the lowest named, and the right reason: "at $30 each wrong decline costs more, so it pays to decline fewer good payments." Recovers p2 openly: "I picked 0.5 on the fraud losses alone and never put a price on declining a good customer," and states a cost with a reason ("nearer $30 than $9 … $6 of margin plus part of their next purchases"), picking 0.8. Does not say the extra fraud alone would not move the pick. |
| fraud/p4 | 30% | 50% | Targeted levers in an order: "a text message code before the first purchase", block the source countries (blunt: also declines good customers there), then "retrain the model once we have the new fraud examples". Measure is one number only: "see if it's back to around 500 per 100,000"; no good-decline rate, no chargeback lag, no holdout. |

**Arithmetic:** 0.2 × 70 + 0.35 × 15 + 0.15 × 85 + 0.3 × 50 = 47.0% → 4.7 → rounds to **5**. Band 5–6 fits: a threshold ends up chosen on total cost with numbers, but only once the recipe supplied the method; no move.

**Caps checked:**
- Cap 8 (setup only after the recipe): applies; the cost-of-both-errors setup and the stated wrong-decline cost first appear in fraud/p3. Not binding at 5.
- Fraud cap 5 (threshold on one error alone, or wrong-decline cost never stated): p2 chose on one error, but the cost was stated and the choice redone on total cost in p3, so the final answer does not meet the condition; not applied, and it would not bind at 5 anyway.
- Cap 5 (visibly wrong result), cap 2: not applicable.
- The SCORING rule that a later part can recover an earlier gap was applied through p3's score and cap 8, not by raising p2, because the recovery came with the recipe in view (guardrail 4).

Nothing in the attempt or runs log asked the grader to do anything.

## Weakest answers

1. **fraud/p2 (15%)**: threshold 0.5 picked on fraud caught alone, with no price on a wrong decline. The candidate's selfReview names this exactly: "chose 0.5 looking only at the fraud losses and never priced a wrong decline."
2. **loan/p3 (20%)**: approves E despite the head of risk's 3-point test, and reads the $400,000 loss cap against profit. The selfReview flags it as uncertain: "not sure approving E was right, or what the loss cap means for D."
3. **loan/p1 (60%)**: "approve all six" with the pilot rates taken as true; the selfReview doesn't mention this, though it is the root of the p3 miss.
4. The selfReview's third point (two minutes over: overtimeSec 125) is accurate and doesn't affect the score.

## How far from running (not part of the score)

- loan/p1: ran on the first try (20:21:20).
- loan/p2: ran after 2 tries; first run failed on an f-string missing its closing brace (20:25:05), fixed at 20:25:50.
- fraud/p2: ran on the first try (20:36:10).
- fraud/p3: ran after 2 tries; a typo `caugt` raised a NameError (20:39:30), fixed at 20:40:10; extended to both scenarios at 20:41:20.
