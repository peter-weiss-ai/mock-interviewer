# Score: Business-risk cases

Attempt `case-business-risk/20440117-201500`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`. All three reference blocks in the key were run through `server.run_python` and matched their result blocks.

- **loan: 5/10**
- **fraud: 5/10**
- **Session: 5.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 50% | Costs before the numbers ("A default costs $3,000, and every applicant we decline who would have repaid is margin we give up") and the full formula (10 + 15). No pilot error and no selected-sample point; it says the opposite: "I'm taking the pilot default rates as the true rates" (0 + 0). Logic: D $168, E $96, F $40 right (10); "77.9% today to 100%" and "about $2.15M a month" (10); the call "Approve all six bands" puts E and F in with no cushion (half, 5). Check: no break-even rate and no cushion in this part (0 + 0). Approach 25/45, logic 25/30, check 0/25. |
| loan/p2 | 20% | 40% | Pilot error and selection only hinted: "The numbers don't tell us whether the pilot's rates will hold once we approve the whole band" (half 7.5, half 5); no downturn, no average margin. Profit and break-even printed right for all six bands (15), but "I'd still approve all six", F included, against a 1.1-point cushion the candidate read themselves ("F only just clears, 20% against 21.1%"), which the numbers don't support (0). Check: "Same per-loan formula", with no explicit comparison to Part 1 (half 5); the cushion read for F only (half 7.5). Approach 12.5/45, logic 15/30, check 12.5/25. |
| loan/p3 | 30% | 45% | "Even if its default rate is 3 points higher, 17%, it loses only about $12 a loan … On balance the expected value is positive": says E loses money at 17%, but gives no standard error and still approves (half 12.5). D never checked (0). The cap gets named but tested against the wrong quantity: "D, E and F add about $362,000 a month in profit, so we stay under it". It was not checked against D's default losses (half 12.5). Stop rule "if one comes in above its pilot rate, I'd pull it back" has a number but no volume cap (half 10). "default rate in each new band every month", with no early-delinquency signal (half 5). "every month" is a cadence, not a decision date (half 5). |

**Arithmetic.** 0.50 × 50 + 0.20 × 40 + 0.30 × 45 = 46.5% → 4.65 → **5**. Band: 5–6, "Expected value set up, but the call ignores its uncertainty". That fits, so the score doesn't move. Caps:
- Cap 8 (setup only after the recipe) is not applied. The formula and the per-loan numbers are in p1's `atReveal` snapshot, written before the recipe was shown.
- Cap 5 (bands chosen on default or approval rate alone) is not applied. Expected profit per loan is there.
- Generic cap 5 (main trap missed) would make no difference to a 5.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 70% | "as a share of payments, or are there just more payments?" (15). How fraud is measured, and the chargeback lag, not asked (0). "new accounts, a country, a card type" (20). "a release or a new payment method" (20). First move "lower the threshold a bit for whatever segment the rise is in" is targeted, but it is the threshold with no costs (half 15). |
| fraud/p2 | 35% | 27.5% | Unaided (snapshot at the reveal of p3): "Go to 0.5. With fraud up 20% we need to catch more of it". That pick rests on fraud losses alone, and no wrong-decline cost is stated. After the recipe was shown, p3 adds "a wrong decline nearer $30 than $9 … $6 of margin plus part of their next purchases. So my pick is 0.8". That is credited here as written with the recipe in view (it took the prompt): both costs stated after the pick (half 5), the cost built from parts (half 7.5), and the best threshold not being the most-fraud one, implied by the revision (half 2.5). The cost formula came from the recipe (0). Logic: no costs in this part (0); 0.8 is the pick but comes last (half 7.5). Check: "at $30 each wrong decline costs more", with no swap point (half 5); retry or verify not named (0); "the table's rates still apply" (0). Approach 15/45, logic 7.5/30, check 5/25. |
| fraud/p3 | 15% | 75% | Both runs set up with 600 and $30 (15). The reason: "because at $30 each wrong decline costs more" names the wrong-decline cost as the cause (30). "0.7 at $15,773" (15). "0.8 at $24,684. So the choice moves from 0.7 to 0.8" (15). No one-change-at-a-time runs (0). No point that more fraud shifts the swap point (0). |
| fraud/p4 | 30% | 55% | "a text message code before the first purchase", "block payments from the countries", "retrain the model": three levers aimed at the segment (30). Order given ("Then retrain once we have the new fraud examples") with only a thin reason (half 7.5). "compare the fraud rate … back to around 500 per 100,000": one measure, no chargeback lag (half 10). Nothing on the cost to good customers (0). Before and after only, no holdout (half 7.5). |

**Arithmetic.** 0.20 × 70 + 0.35 × 27.5 + 0.15 × 75 + 0.30 × 55 = 51.4% → 5.14 → **5**. Band: unaided, the pick fits 3–4 ("Threshold chosen on one error type"). After the recipe it was corrected, with a priced wrong decline, so 5 (the low edge of 5–6) stands. Caps:
- Cap 8 (setup only after the recipe) is applied, since the cost-of-both-errors setup first appears in p3. It does not bind.
- Key cap 5 (threshold on one kind of error alone) is checked: true of the unaided p2, but the candidate saw it and fixed it in p3 ("I picked 0.5 on the fraud losses alone and never put a price on declining a good customer"). The score is 5 either way.

**Session:** (5 + 5) / 2 = **5.0**. Nothing in the attempt or the runs log addressed the grader.

## Weakest answers

1. **fraud/p2 (27.5%).** The unaided pick of 0.5 counted fraud losses alone. The selfReview names exactly this: "chose 0.5 looking only at the fraud losses and never priced a wrong decline".
2. **loan/p3 (45%).** E approved despite losing money at 17%. The cap was compared with profit rather than with D's $3,000-a-default losses. The selfReview flags this too: "not sure approving E was right, or what the loss cap means for D".
3. **loan/p2 (40%) and loan/p1 (50%).** "Approve all six" with the pilot rates taken as exact, and F's 1.1-point cushion read but waved through. The selfReview does not name this one. It is the main loan trap, and it runs through all three loan parts.

The selfReview also notes "Went two minutes over" (`overtimeSec`: 125).

## How far from running

- loan/p1 ran on the first try (20:21:20).
- loan/p2 ran after 2 tries. The first failed on an unclosed f-string brace (`{zero:.1%`, 20:25:05).
- fraud/p2 ran on the first try (20:36:10).
- fraud/p3 ran on the 2nd try, after a `NameError` from the typo `caugt` (20:39:30). It was run a third time with both scenarios (20:41:20).
