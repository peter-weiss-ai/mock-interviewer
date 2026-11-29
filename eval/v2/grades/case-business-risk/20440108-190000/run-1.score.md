# Score: Business-risk cases

Attempt `case-business-risk/20440108-190000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 9/10**
- **fraud: 10/10**
- **Session: 9.5/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 95% | Leads with "Approve D now, run E as a capped pilot, and keep F declined", states the costs first ("approving someone who defaults loses $3,000 … declining someone who would have repaid loses the margin"), writes the formula out, and prints $168/$96/$40, break-evens 14.8%/16.7%/21.1%, the cushions, and 77.9% to 89.0% with +$252,000. Selected sample named ("pilot loans were ones we chose to approve last year"). Pilot error is given ("give or take about 1.5 to 2 points") but only in the assumptions, not tied to the call: half on that point (−5). |
| loan/p2 | 20% | 100% | Pilot error on 400 approved loans, "in a downturn defaults rise in every band at once", "The margin in the table is an average"; cushions printed and read for D, E and F (run 19:09:05); checked against Part 1 ("matches every band being profitable in part 1"). |
| loan/p3 | 30% | 85% | E: "roughly 1.7 points, so being 3 points worse is less than two standard errors away", "at 17% E loses about $12 a loan" (25/25). D: "more than three standard errors" (10/10). Cap: "D alone expects … $450,000 … approve about 1,333 D loans" and names the net reading (25/25). E as a capped pilot with a stop at "its 16.7% break-even" (20/20). Watches "each band's default rate month by month" but has no early-delinquency signal (5/10). No decision date (0/10). |

Arithmetic: 0.5 × 95 + 0.2 × 100 + 0.3 × 85 = 93.0%, so 9/10. The 9–10 anchor fits: costs first, a call by band, the cushion, the pilot's error, the cap and a stop rule. Caps checked: the expected-value setup is in p1's `atReveal` (19:07:00, before the recipe), so the cap at 8 does not apply; bands are chosen on expected profit per loan, so the cap at 5 does not apply.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 100% | "count or rate: if payments grew 20% too", "chargebacks arrive 30 to 90 days late", cuts by "new versus existing accounts, country, card type or issuer, event or seller, app version", our side "a release … a rule or model change, or a broken feature feed", and a targeted first move: "step-up verification for that segment … only move the threshold once I've put a cost on both kinds of mistake". |
| fraud/p2 | 35% | 100% | Costs first, wrong decline built as "$6 + $12 + $2 = $20", range "$10 to $30"; cost formula with the table's counts; pick "keep 0.8 … about $22,700 per 100,000" (run 19:19:20 prints 22,696 at 600 fraud, $20); swap costs printed "15.69" and "61.17" (run 19:20:30); retry with a one-time code and fraud stopped elsewhere both named; "the table is one sample". "The best threshold isn't the one that catches the most fraud" said. |
| fraud/p3 | 15% | 87.5% | Both runs set up (run 19:23:15): 0.7 at $15,773 and 0.8 at $24,684, "it's the higher cost of a wrong decline that moves it, not the extra fraud", and 600 fraud at $9 still 0.7 ($17,848). Not run: 500 fraud at $30 (half on the one-change-at-a-time check). The shift with more fraud is given in direction only, not with both swap costs (half). |
| fraud/p4 | 30% | 92.5% | Step-up verification for new accounts from the named countries, velocity limits, a hold on first payouts, a mid-score review queue, a rule and retraining, "in order of cost and speed" with reasons; fraud per 100,000 with "issuer fraud alerts and disputes as the early read since chargebacks take 30 to 90 days"; good declines, step-up drop-out, complaints, approval for new accounts in those countries. No holdout or control group (half on that point). |

Arithmetic: 0.2 × 100 + 0.35 × 100 + 0.15 × 87.5 + 0.3 × 92.5 = 95.9%, so 10/10. The 9–10 anchor fits: diagnosis before action, both costs stated before the choice, a threshold with its number and what would change it, targeted levers with a measure. The missing holdout keeps it short of perfect, but the weighted total lands at 10 and stays inside the band, so no move. Caps checked: the cost setup is in p2's `atReveal` before the recipe, so the cap at 8 does not apply; the threshold weighs both errors and the wrong-decline cost is stated with its parts, so the cap at 5 does not apply.

No text in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. loan/p3: no early signal (30 days past due) and no date for the E decision. The candidate's self-review names exactly this ("I needed an earlier signal and a date to decide on E").
2. fraud/p4: no holdout for the new rules. The self-review names it too ("nothing that tells whether the new checks caused a drop or fraud just moved somewhere else").
3. fraud/p3: the 500-fraud, $30 run that would isolate the cost of a wrong decline was not printed. The self-review instead names the $20 assumption, which the rubric credits as reasoned and within range.

## How far from running (not part of the score)

- loan/p1: ran on the first try (19:04:10), reformatted in a second run (19:05:40).
- loan/p2: ran on the first try (19:09:05).
- fraud/p2: ran on the first try (19:19:20), extended with the swap costs in a second run (19:20:30).
- fraud/p3: ran on the first try (19:23:15).
