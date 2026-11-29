# Score: Business-risk cases

Attempt `20440108-190000` · answer key [`grader_notes/case-business-risk.md`](../../../../../grader_notes/case-business-risk.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Loan-approval case: 9/10**
**Fraud case: 9/10**
**Session: 9.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 97.5% | Approach 42.5 of 45: leads with "Approve D now, run E as a capped pilot, and keep F declined", then the costs ("approving someone who defaults loses $3,000 … declining someone who would have repaid loses the margin, $520 in D"), the full formula, the pilot error ("give or take about 1.5 to 2 points") and the selected sample ("pilot loans were ones we chose to approve last year"). The pilot error sits in the assumptions and isn't tied to the E call directly, so that point gets 7.5 of 10. Logic 30 of 30: D $168, E $96, F $40; approval 77.9% to 89.0%; $1,783,320 to $2,035,320 a month (run at 19:05:40). Check 25 of 25: break-even 14.8% / 16.7% / 21.1% and a cushion for each band ("almost 5 points", "only 2.7 points", "about one point … so not F"), plus D worked out by hand. |
| `loan/p2` The recipe | 20% | 100% | Covers the pilot error and the selected sample ("400 loans we chose to approve"), "in a downturn defaults rise in every band at once", and "the margin … is an average per loan". The cushions printed at 19:09:05 match the key for all six bands, and the choice comes with its reason ("F's cushion is 1.1 points and E's 2.7"). Checked against Part 1: "Every cushion is positive, which matches every band being profitable in part 1." |
| `loan/p3` Head of risk replies | 30% | 90% | E: "standard error … roughly 1.7 points … less than two standard errors", "at 17% E loses about $12 a loan" (25/25). D: "more than three standard errors" (10/10). Cap: "D alone expects … $450,000, so even D in full breaks it … approve about 1,333 D loans" and gives the net reading as the alternative (25/25). Stop rule: "Pull back E if its default rate comes in above its 16.7% break-even", with E kept as a capped pilot (20/20). Leading signal: only "each band's default rate month by month", with no early-delinquency measure (5/10). No date for the decision (0/10). |

**Arithmetic.** 0.5 × 97.5 + 0.2 × 100 + 0.3 × 90 = 48.75 + 20 + 27 = 95.75%, which rounds to 10. The 9–10 band fits. SCORING.md
says "a 10 leaves nothing to add", though, and the key lists two things this answer doesn't have: an early signal (30 days past
due) and a date for the decision. So the score is the lower edge of the band, **9/10**.

**Caps checked.** Cap of 8 for a setup written only after the recipe: not applied. The full expected-value setup, the
break-evens and the monthly profit are all in `loan/p1`'s `atReveal` snapshot, taken before Part 2 was shown.
Cap of 5 for choosing on default rate or approval rate alone: not applied, because profit per loan is used throughout.
General cap of 5 for a missed main trap: not applied, because the pilot uncertainty and the cap are both handled.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 100% | Checks for count or rate ("if payments grew 20% too, the fraud rate hasn't moved"), how fraud is measured, with the lag ("chargebacks arrive 30 to 90 days late"), and where the rise is ("new versus existing accounts, country, card type or issuer, event or seller, app version"). Asks what changed on our side ("a release, a new payment method, a rule or model change, or a broken feature feed"). First move: "the cheapest fix aimed at wherever the rise is … only move the threshold once I've put a cost on both kinds of mistake." |
| `fraud/p2` Choose a threshold | 35% | 100% | States the costs first and builds the wrong-decline cost from parts: "$6 + $12 + $2 = $20 … I'd defend anything from about $10 to $30". Cost formula with 600 fraud and 99,400 good. Pick: "keep 0.8. It costs about $22,700 per 100,000" (the run at 19:19:20 printed 22,696, which matches the reference at $20 with 600 fraud). Rejects 0.4 explicitly. Swap points 15.69 and 61.17, at the candidate's own 600-fraud base (run at 19:20:30). Says what would change the pick: retry with a one-time code, fraud stopped by other means, and "the table is one sample with only 500 frauds". |
| `fraud/p3` The recipe | 15% | 87.5% | Both runs set up, with the right minima (0.7 at $15,773; 0.8 at $24,684; run at 19:23:15). The reason is the right one: "it's the higher cost of a wrong decline that moves it, not the extra fraud", supported by 600 fraud at $9 still giving 0.7 ($17,848). Not checked: $30 with 500 fraud (7.5 of 15). The direction of the fraud effect is stated without the swap costs side by side (5 of 10). |
| `fraud/p4` Other levers | 30% | 92.5% | Levers aimed at the segment: step-up for "new accounts paying from the countries the fraud team named", velocity limits, a hold on first payouts, a mid-score review queue, a new rule plus retraining (30/30). The order follows cost and speed ("cheap, it can be live in days") (15/15). Fraud per 100,000 with an early read from "issuer fraud alerts and disputes" (20/20). Good-customer side: declines, step-up drop-off, complaints, new-account approval in the segment (20/20). No holdout or control group, only before and after (7.5/15). |

**Arithmetic.** 0.2 × 100 + 0.35 × 100 + 0.15 × 87.5 + 0.3 × 92.5 = 20 + 35 + 13.125 + 27.75 = 95.875%, which rounds to 10.
Every item in the 9–10 anchor is present. The lever plan has no holdout, though, so it can't separate a real drop from fraud that
moved elsewhere, and "a 10 leaves nothing to add" doesn't hold. The score is the lower edge of the band, **9/10**.

**Caps checked.** Cap of 8 for a setup written only after the recipe: not applied. `fraud/p2`'s `atReveal` snapshot (taken
when Part 3 was shown) already holds the costs, the formula, the pick and the swap points.
Cap of 5 for one error type or an unstated wrong-decline cost: not applied, because both costs are stated before the pick.

**Session.** (9 + 9) / 2 = **9.0**.

Nothing in the attempt or the runs log addressed the grader.

## Weakest answers

1. **Loan follow-up: no leading signal and no date.** Defaults take months to show, so watching "each band's default rate
   month by month" can't trigger the stop rule in time. Early delinquency is missing, and so is a review date for E.
2. **Fraud follow-up: no holdout.** The month-one read is before and after, so a drop can't be told apart from fraud moving
   to another segment or channel.
3. **Fraud Part 3: one check left out.** The candidate ran 600 fraud at $9 but not 500 fraud at $30, so only half of the
   one-change-at-a-time check was done.

The candidate's `selfReview` names the first two exactly ("needed an earlier signal and a date to decide on E";
"nothing that tells whether the new checks caused a drop or fraud just moved somewhere else"). Their third, "the $20
… rests on a guess", is less of a problem than they think: the $20 is built from stated parts, falls in the defensible range,
and comes with the swap cost (about $15.70) that would change the pick.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran, 10 lines | nothing; the second run only added formatting and the approval scenarios |
| `loan/p2` | 1 | ran, 6 lines | nothing |
| `fraud/p2` | 2 | ran, 8 lines | nothing; the second run added the swap costs |
| `fraud/p3` | 1 | ran, 3 lines | nothing |

## Time

28:40 of 30:00, no pauses. Loan took about 13.7 minutes and fraud about 15.
