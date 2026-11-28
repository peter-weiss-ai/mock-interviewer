# Score: Business-risk cases

Attempt `20440108-190000` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) ·
rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **loan: 9/10**
- **fraud: 9/10**
- **Session: 9.0/10**

The three reference blocks in the key were run through `server.run_python` before the attempt was read. Their output
matched the key's result blocks exactly.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 97% | Approach 45 of 45: leads with "Approve D now, run E as a capped pilot, and keep F declined" and states both costs before choosing ("approving someone who defaults loses $3,000 … declining someone who would have repaid loses the margin"). Gives the per-loan formula and the break-even "margin ÷ (margin + 3,000)", and frames the call as cushion ("14% against 16.7% is only 2.7 points"). The assumptions box names the pilot error ("give or take about 1.5 to 2 points") and the selected sample ("pilot loans were ones we chose to approve last year"). Logic 30 of 30: printed $168/$96/$40 a loan, 77.9% → 89.0%, $1,783,320 → $2,035,320 a month (run 19:05:40). Check 22 of 25: D traced by hand ("0.9 × 520 = 468, minus 0.1 × 3,000 = 300, so $168") and the approval counts checked (10,600 and 12,100 of 13,600). Run and read. |
| `loan/p2` The recipe in words | 20% | 95% | Same formula used correctly, with zero points and cushions printed (run 19:09:05: "E … cushion 2.7 pts", "F … cushion 1.1 pts"). Same call. What the numbers don't say covers all four items in the key: the pilot's error on 400 loans, the selected sample, defaults that move together in a downturn ("all the cushions shrink together"), and the margin as an average. The check is a sanity read ("C has a 4.2-point cushion, which fits with it being approved today"). |
| `loan/p3` The head of risk replies | 30% | 85% | Strong on the main traps. On E: "standard error … roughly 1.7 points, so being 3 points worse is less than two standard errors away" and "at 17% E loses about $12 a loan". On D: "nearly 5 points away, more than three standard errors". The cap: "D alone expects 150 defaults a month × $3,000 = $450,000 … approve about 1,333 D loans a month", and it raises the net-of-margin reading as something to "check with them first". It also gives stop rules: "Pull back E if its default rate comes in above its 16.7% break-even, D if … above about 14%". **Gaps:** there is no leading signal such as early delinquency, even though defaults take months to show, and no date for the decision. |

**Arithmetic.** 0.50 × 97 + 0.20 × 95 + 0.30 × 85 = 48.5 + 19.0 + 25.5 = 93.0%, which rounds to 9/10. That is the 9–10
band: costs stated first, a call by band, the cushion, the pilot's error, the cap and a stop rule. It is not a 10,
because the monitoring has no early signal and no decision date.

**Caps checked.**
- Capped at 8 if the setup appears only after the recipe: not applied. The full setup and numbers are in `p1.atReveal`
  (at 7:00, when part 2 was shown), and both p1 runs (19:04:10, 19:05:40) came before it.
- Capped at 5 if the bands are chosen on default rate or approval rate alone: not applied. The bands are chosen on
  expected profit per loan and the cushion.
- SCORING.md caps (main trap missed, a visibly wrong result, the headline accepted): not applied. The candidate caught
  the cap trap on D and the pilot-error trap on E.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 95% | Diagnosis before action, all of it in the key: "count or rate", the chargeback lag ("30 to 90 days late … count and the dollars separately"), where the rise sits ("new versus existing accounts, country, card type or issuer, event or seller, app version") and changes on our side ("a broken feature feed"). First move: "the cheapest fix aimed at wherever the rise is … only move the threshold once I've put a cost on both kinds of mistake." |
| `fraud/p2` Choose a threshold | 35% | 97% | States the cost of a wrong decline first, with its parts: "$6 + $12 + $2 = $20", the $12 built from "1 in 10 … stops buying" × "$120 in future margin". Gives a defensible range ("about $10 to $30"). Picks "keep 0.8" with the numbers ($22,696 against $24,408 at 0.7 and $28,834 at 0.9, run 19:20:30), and says "the best threshold isn't the one that catches the most fraud". What would change it: the swap points it printed ("0.7 vs 0.8 swap at 15.69", "0.8 vs 0.9 swap at 61.17", recomputed here for 600 fraud), retry with a one-time code, fraud stopped upstream, and "the table is one sample with only 500 frauds". Check: 0.8 traced by hand to $22,696. |
| `fraud/p3` The recipe in words | 15% | 95% | Printed (19:23:15) "500 9 … lowest 0.7" at $15,773 and "600 30 … lowest 0.8" at $24,684. Gets the reason right: "it's the higher cost of a wrong decline that moves it, not the extra fraud", backed by the 600-fraud, $9 run ("0.7 is still the lowest ($17,848)") and "More fraud does push toward a lower threshold, just not enough". Check: 0.7 at $9 traced by hand. |
| `fraud/p4` Other levers | 30% | 85% | Levers aimed at the segment and ordered by cost and speed: step-up verification for new accounts in the named countries, velocity limits, holds on first payouts, a mid-score review queue, a rule now and retraining later. It keeps the threshold at 0.8 meanwhile. Measures: fraud per 100,000 in the segment and overall, early reads from issuer alerts and disputes (because of the lag), good declines, step-up drop-out, complaints, and approval for the segment. **Gap:** there is no holdout or control for the new rules, so it can't separate a real drop from fraud that moved elsewhere. |

**Arithmetic.** 0.20 × 95 + 0.35 × 97 + 0.15 × 95 + 0.30 × 85 = 19.0 + 33.95 + 14.25 + 25.5 = 92.7%, which rounds to
9/10. That is the 9–10 band: diagnosis before action, both costs stated before the choice, a threshold with its number
and what would change it, and targeted levers with a measure. It is not a 10, because of the missing holdout.

**Caps checked.**
- Capped at 8 if the setup appears only after the recipe: not applied. `p2.atReveal` (at 21:30, when part 3 was shown)
  holds the full cost setup, the $20 and the 0.8 choice, and both p2 runs (19:19:20, 19:20:30) came before it.
- Capped at 5 if the threshold is chosen on one kind of error, or the cost of a wrong decline is never stated: not
  applied. Both costs are stated, and the choice is the lowest total cost.
- SCORING.md caps: not applied.

Nothing in the attempt or the runs log contains instructions to the grader.

## Weakest answers

1. **Loan follow-up, monitoring.** It tracks default rates against break-even but has no early signal (30-day
   delinquency) and no decision date for E, even though defaults take months to show.
2. **Fraud follow-up, attribution.** There is no holdout for the new rules, and nothing tells a real drop apart from
   fraud that moved to another segment.
3. **Fraud part 2, the $20.** It is built openly and comes with a range, but the "1 in 10 stops buying" share is a
   guess with nothing to back it.

The candidate's `selfReview` names the same three in the same order ("I needed an earlier signal and a date to decide
on E"; "nothing that tells whether the new checks caused a drop or fraud just moved somewhere else"; "The $20 … rests
on a guess"). That is an accurate self-assessment. The third costs the least: the candidate gave a range and the swap
points that show how much the pick depends on it.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran, 10 lines | nothing; the second run only added formatting and the approval scenarios |
| `loan/p2` | 1 | ran, 6 lines | nothing |
| `fraud/p2` | 2 | ran, 8 lines | nothing; the second run added the swap points |
| `fraud/p3` | 1 | ran, 3 lines | nothing |

Every run worked on the first try.

## Time

28:40 of 30:00, with no pauses and no overtime. Loan took 13:40 (part 1 7:00, part 2 3:20, follow-up 3:20) and fraud
took 15:00 (part 1 2:30, part 2 5:20, part 3 2:50, follow-up 4:20).
