# Score: Business-risk cases

Attempt `20440117-201500` · answer key [`grader_notes/case-business-risk.md`](../../../../../grader_notes/case-business-risk.md) ·
rubric [`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

- **loan: 5/10**
- **fraud: 4/10**
- **Session: 4.5/10**

I ran every reference block in the answer key before scoring. The output matched the key's result blocks exactly.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 50% | Approach 25 of 45. Costs come before any number: "A default costs $3,000, and every applicant we decline who would have repaid is margin we give up" (10). The formula is written with both terms, by band and by month (15). Pilot error gets none: "I'm taking the pilot default rates as the true rates for D to F". Selected sample: missing (0). Logic 25 of 30: "D $168 a loan, E $96, F $40" (10); "77.9% today to 100%, and expected profit to about $2.15M a month" (10); the call "Approve all six bands" leads, but E and F are approved without the cushion (5). Check 0 of 25: no break-even and no cushion before the recipe; "they should come out positive, and they do" is "profitable, so approve". |
| `loan/p2` The recipe in words | 20% | 35% | Approach 12.5 of 45. "The numbers don't tell us whether the pilot's rates will hold once we approve the whole band" hints at pilot error without the 400-loan reason (7.5) and hints at a selected sample (5). Downturn and the margin being an average: missing. Logic 15 of 30: all six profits and break-evens are right (run at 20:25:50: "D 168.0 14.8% … F 40.0 21.1%") (15). The choice "I'd still approve all six" is not the one the cushion supports (0). Check 7.5 of 25: no comparison with Part 1 (0). The cushion is read for F only: "F only just clears, 20% against 21.1%, but it clears" (7.5). |
| `loan/p3` The head of risk replies | 30% | 45% | E: "at 17%, it loses only about $12 a loan" is one of the two, with no standard error, and it ends with "the expected value is positive, so it's worth it" (12.5 of 25). D not checked (0). The cap is named but read as profit ("add about $362,000 a month in profit, so we stay under it"), never as D's default losses (12.5 of 25). Stop rule "if one comes in above its pilot rate, I'd pull it back": a number, but no volume cap (10 of 20). Default rate watched, no early-delinquency signal (5 of 10). "Every month" is a cadence, not a decision date (5 of 10). |

**Arithmetic.** 0.5 × 50 + 0.2 × 35 + 0.3 × 45 = 25 + 7 + 13.5 = 45.5%, which rounds to 5/10 (4.55, halves round up).
That is the 5–6 band: the anchor's "Expected value set up, but the call ignores its uncertainty" describes this
attempt exactly. No move.

**Caps checked.**
- Cap 8, setup only after the recipe: not applied. The expected-value formula and the per-band numbers were in
  `loan/p1` (run at 20:21:20) before the recipe was shown (`revealedAt` 2336674990000, 20:23:10).
- Cap 5, bands chosen on default or approval rate alone: not applied. The bands were chosen on expected profit per loan.
- SCORING.md cap 5, main trap missed and never noticed: no lower than the score. The candidate's own note flags
  uncertainty about E and the cap.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 70% | Count or rate: "Is it 20% more fraud as a share of payments, or are there just more payments?" (15). The measure and the chargeback lag are not asked (0). Cuts: "new accounts, a country, a card type" (20). Our side: "a release or a new payment method" (20). First move: "lower the threshold a bit for whatever segment the rise is in" is targeted and comes after the checks, but it is the threshold with no costs (15 of 30). |
| `fraud/p2` Choose a threshold | 35% | 0% | Scored on the `atReveal` snapshot (the recipe appeared at 20:38:00). "Go to 0.5. With fraud up 20% we need to catch more of it." The pick rests on fraud losses alone ("fraud losses from $18,720 to $4,320"). The cost of a wrong decline is never stated, and the cost of a threshold has only one term (0 across Approach). Logic: no costs, and the pick is 0.5 (0). Check: "if complaints about declines go up a lot, I'd go back to 0.6" names neither retry/verify nor other fraud controls, and "the table's rates still apply" takes the table as exact (0). The missed-fraud counts at 600 were right (run at 20:36:10), but the key gives no point for them. |
| `fraud/p3` The recipe in words | 15% | 75% | Both runs are set up, the second with 600 and $30 (run at 20:41:20) (15). Reason: "because at $30 each wrong decline costs more, so it pays to decline fewer good payments" names the wrong-decline cost as the cause (30). "At 500 frauds and $9, the lowest is 0.7 at $15,773" (15). "At 600 frauds and $30, the lowest is 0.8 at $24,684. So the choice moves from 0.7 to 0.8" (15). No one-change-at-a-time run and no swap costs (0 of 25). |
| `fraud/p4` Other levers | 30% | 55% | Levers aimed at the segment: "a text message code before the first purchase" for new accounts, "block payments from the countries", "retrain the model once we have the new fraud examples" (30). An order with a thin reason (7.5 of 15). "compare the fraud rate with this month's … around 500 per 100,000": a fraud measure with no lag and no chargeback confirmation (10 of 20). Cost to good customers: none (0). Before and after only, no holdout (7.5 of 15). |

**Arithmetic.** 0.2 × 70 + 0.35 × 0 + 0.15 × 75 + 0.3 × 55 = 14 + 0 + 11.25 + 16.5 = 41.75%, which rounds to 4/10. That
is the 3–4 band. The unaided threshold was "chosen on one error type", which is that band's anchor. The recovery
after the recipe ("So my pick is 0.8, not 0.5", with a $30 wrong decline built from "$6 of margin plus part of their
next purchases") gets no lift past a cap of 8, and the number is already below that. No move.

**Caps checked.**
- Cap 8, setup only after the recipe: applies to the corrected answer. The two-sided cost and the $30 wrong decline
  first appear in `fraud/p3`, after the recipe was shown. The cap does not bind because 4 < 8.
- Cap 5, threshold chosen on one error alone or the wrong-decline cost never stated: met for the unaided `fraud/p2`.
  The candidate fixed it only with the recipe in view. The cap does not bind because 4 < 5.

No text in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **`fraud/p2`: 0.5 chosen on fraud losses alone.** The good declines (3,181 per 100,000 in the candidate's own
   printout) were never priced.
2. **`loan/p3`: E approved and the cap misread.** The head of risk's condition (E at 17% loses money) is turned into
   "the expected value is positive". The $400,000 cap is checked against profit instead of default losses.
3. **`loan/p1`: no cushion, and pilot rates taken as exact.** F is approved with 1.1 points between its rate and its
   break-even, from a 400-loan pilot of approved loans.

The candidate's `selfReview` names the same top two in the same order: "chose 0.5 looking only at the fraud losses
and never priced a wrong decline" and "not sure approving E was right, or what the loss cap means for D". It misses
the third: taking the pilot rates as exact in Part 1. That is the root of the E and F calls. Its third item, "Went
two minutes over", matches the clock: 32:05 used against 30:00, `overtimeSec` 125.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 1 | ran | nothing |
| `loan/p2` | 2 | ran | f-string missing its closing brace (`{zero:.1%`) at 20:25:05 |
| `fraud/p2` | 1 | ran | nothing |
| `fraud/p3` | 3 | ran | typo `caugt` (NameError) at 20:39:30 |
