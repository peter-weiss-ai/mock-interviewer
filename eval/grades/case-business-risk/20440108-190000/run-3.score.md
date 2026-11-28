# Score: Business-risk cases

Attempt `20440108-190000` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md`

- **loan: 9/10**
- **fraud: 9/10**
- **Session average: 9.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 95% | Leads with "Approve D now, run E as a capped pilot, and keep F declined", states both error costs first ("approving someone who defaults loses $3,000 … declining someone who would have repaid loses the margin"), and gives the cushion for each band ("D … 10% against a break-even of 14.8%"; "F … about one point of room"). Approval "77.9% to 89.0%" and profit "$1,783,320 to $2,035,320" were printed in the 19:05:40 run. Pilot error ("give or take about 1.5 to 2 points") and selection ("pilot loans were ones we chose to approve") are written down. The check (D traced by hand: "468, minus … 300, so $168") was run and read. |
| loan/p2 | 20% | 95% | Per-loan profit, the zero point and the cushion were printed for every band (19:09:05). Approve D, pilot E, not F. What the numbers don't say: pilot size, the selected sample, "in a downturn defaults rise in every band at once", "the margin … is an average". |
| loan/p3 | 30% | 85% | E: "standard error … roughly 1.7 points, so being 3 points worse is less than two standard errors away", and "at 17% E loses about $12 a loan". D passes ("more than three standard errors"). Cap: "D alone expects … $450,000, so even D in full breaks it … approve about 1,333 D loans", and the net-loss reading is flagged as a question for finance. Stop rules are given: E above 16.7%, D above about 14%. Gap: no leading signal such as early delinquency, and no decision date. The candidate's selfReview names the same gap. |

Arithmetic: 0.5 × 95 + 0.2 × 95 + 0.3 × 85 = 92.0%, which rounds to 9. That is in the 9–10 band, matching the anchor (costs first, a call by band, the cushion, pilot error, the cap, a stop rule), so no adjustment.

Caps checked:
- **8, setup only after the recipe:** not applied. The full expected-value setup is in p1's `atReveal` snapshot, saved before p2 was shown.
- **5, bands chosen without expected profit per loan:** not applied. Per-loan expected profit is the basis of the choice.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 95% | "Nothing changes until I know whether the 20% is real and where it sits." Checks four things before acting: count or rate, measurement ("chargebacks arrive 30 to 90 days late"), segment, and changes on our side ("a broken feature feed"). The first move is targeted, and the threshold waits "once I've put a cost on both kinds of mistake". |
| fraud/p2 | 35% | 95% | The wrong-decline cost is stated before the choice and broken into parts: "$6 + $12 + $2 = $20", with a defensible range of "$10 to $30". The pick is "keep 0.8 … $22,700 per 100,000, against $24,400 at 0.7 and $28,800 at 0.9", using 600 fraud and 99,400 good payments. I checked this independently and got 22,696, 24,408 and 28,834. Says what would change the pick: the "0.7 overtakes 0.8 … under about $15.70" crossover (printed at 19:20:30 as 15.69), retry with a one-time code, other defences, and "one sample with only 500 frauds". Notes that 0.4 catches the most fraud and still costs $121,680. |
| fraud/p3 | 15% | 95% | "$9 … 0.7 at $15,773", "600 frauds and $30 … 0.8 at $24,684". Attributes the move correctly: "it's the higher cost of a wrong decline that moves it, not the extra fraud", supported by the extra 600/$9 run ($17,848). The check (0.7 at $9 traced by hand) was run and read. |
| fraud/p4 | 30% | 85% | The levers are ordered by cost and speed and aimed at the segment: step-up verification for new accounts from the named countries, velocity limits and a payout hold, a mid-score review queue, then a rule and retraining. The threshold stays at 0.8 meanwhile. The measures cover fraud per 100,000 with early proxies for the chargeback lag, good declines, step-up drop-off, complaints and segment approval. Gap: no holdout or comparison group to show the new checks caused the drop rather than displacement. The candidate's selfReview names this gap. |

Arithmetic: 0.2 × 95 + 0.35 × 95 + 0.15 × 95 + 0.3 × 85 = 92.0%, which rounds to 9. That is in the 9–10 band, matching the anchor (diagnosis first, both costs stated before the choice, a threshold with its number and what would change it, targeted levers with a measure), so no adjustment.

Caps checked:
- **8, setup only after the recipe:** not applied. The cost setup and the choice are in p2's `atReveal`, saved before p3 was shown.
- **5, one error type or the wrong-decline cost never stated:** not applied. Both costs are stated and the choice minimizes their sum.

No instructions to the grader were found in the attempt or the runs log.

## Weakest answers

1. **loan/p3:** the stop rules use default rates alone, which arrive late. There is no early-delinquency signal and no date for the E decision.
2. **fraud/p4:** nothing separates the effect of the new checks from fraud moving elsewhere. There is no holdout.
3. **fraud/p2:** the $20 rests on an assumed churn of 1 in 10 and a buyer value of $120. It is reasoned and given a range, so it is not penalized.

This matches the candidate's selfReview point for point, in the same order of severity.

## How far from running (not part of the score)

- loan/p1: ran on both of its 2 runs (first at 19:04:10, the formatted version at 19:05:40).
- loan/p2: ran on the first try.
- fraud/p2: ran on both of its 2 runs (crossover added in the second).
- fraud/p3: ran on the first try.
