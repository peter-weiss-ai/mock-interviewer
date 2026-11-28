# Score: Business-risk cases

Attempt `case-business-risk/20440108-190000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 9/10**
- **fraud: 9/10**
- **Session: 9.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 95% | Leads with the call ("Approve D now, run E as a capped pilot, and keep F declined"). States both costs before choosing ("approving someone who defaults loses $3,000 … declining someone who would have repaid loses the margin"). Gives the cushion for each band ("14% against 16.7% is only 2.7 points"). Prints approval going from 77.9% to 89.0% and profit going from $1,783,320 to $2,035,320 (run 19:05:40). Names the pilot error and the selection ("pilot loans were ones we chose to approve last year"). Checks D by hand. |
| `loan/p2` The recipe | 20% | 95% | Prints the per-loan profit, the zero point and the cushion for every band (run 19:09:05), and these match the reference. Same call. Says what the numbers don't tell you: the 400-loan pilot, the selected sample, "in a downturn defaults rise in every band at once", and the margin being an average. |
| `loan/p3` Head of risk replies | 30% | 85% | Works out E's standard error ("roughly 1.7 points"), finds that 3 points is under 2 standard errors, and that "at 17% E loses about $12 a loan". D passes the same test. Catches the cap trap ("D alone expects 150 defaults a month × $3,000 = $450,000"), approves about 1,333 D loans, and states the net-of-margin reading as something to confirm with finance. Gives a stop rule at E's 16.7% break-even. Gaps: it watches defaults only, with no early-delinquency signal, and gives the decision no date. |

**Arithmetic:** 0.5 × 95 + 0.2 × 95 + 0.3 × 85 = 47.5 + 19.0 + 25.5 = 92.0%, which rounds to 9/10. That is in the 9–10 band. The anchor asks for costs stated first, a call by band, the cushion, the pilot's error, the cap and a stop rule, and all of them are present. It is not a 10, because the leading signal and the decision date are missing.

**Caps checked:**
- *Cap 8 (setup only after the recipe):* not applied. The expected-value setup and the numbers were in `loan/p1`, and its `atReveal` snapshot was taken at 19:07:00, when Part 2 was shown. Both p1 runs (19:04:10 and 19:05:40) came before that.
- *Cap 5 (bands chosen on default rate or approval rate alone):* not applied. The bands are chosen on expected profit per loan and on the cushion.
- *SCORING.md cap 5 (main trap missed):* not applied. The cushion, the pilot error and the cap are all addressed.
- *SCORING.md cap 5 (visibly wrong result):* not applied. Every printed number matches the reference.
- *SCORING.md cap 2:* does not apply.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 95% | "Nothing changes until I know whether the 20% is real and where it sits." It checks four things: count or rate, the chargeback lag ("30 to 90 days late"), where the rise sits (new accounts, country, card type, seller, app version) and changes on our side ("a broken feature feed"). The first move is targeted: step-up verification. The threshold comes "only once I've put a cost on both kinds of mistake." |
| `fraud/p2` Choose a threshold | 35% | 95% | Costs come first, and the wrong-decline cost is built from its parts: "$6 + $12 + $2 = $20", with a defensible range of "$10 to $30". The pick is to keep 0.8 at $22,696, against $24,408 at 0.7 and $28,834 at 0.9 (run 19:19:20). It says what would change the pick, with numbers: "0.7 overtakes 0.8 if a wrong decline costs under about $15.70" and 0.9 only "above about $61" (run 19:20:30, which uses 600 frauds). It also names retry with a one-time code, fraud stopped some other way, and sampling noise in the table. Says "the best threshold isn't the one that catches the most fraud." |
| `fraud/p3` The recipe | 15% | 95% | Finds 0.7 at $15,773 when a wrong decline costs $9, and 0.8 at $24,684 with 600 frauds at $30 (run 19:23:15). Gets the reason right: "it's the higher cost of a wrong decline that moves it, not the extra fraud." It backs this up with the 600-fraud, $9 case ($17,848). |
| `fraud/p4` Other levers | 30% | 85% | The levers are aimed at the segment and ordered by cost and speed: step-up verification and 3-D Secure, velocity limits, a hold on first payouts, a review queue for scores of 0.6 to 0.8, a rule now and retraining later. It keeps the threshold where it is. The one-month measures are fraud per 100,000 using early issuer alerts, good declines, step-up drop-off, complaints, and approval in the segment. Gap: no holdout or comparison group, so it can't tell whether the drop was caused by the new checks or the fraud just moved elsewhere. |

**Arithmetic:** 0.2 × 95 + 0.35 × 95 + 0.15 × 95 + 0.3 × 85 = 19.0 + 33.25 + 14.25 + 25.5 = 92.0%, which rounds to 9/10. That is in the 9–10 band. The anchor asks for diagnosis before action, both costs stated before the choice, a threshold with its number and what would change it, and targeted levers with a measure, and all of them are present. It is not a 10, because there is no holdout for the new levers.

**Caps checked:**
- *Cap 8 (setup only after the recipe):* not applied. The cost setup, the threshold and the swap points were in `fraud/p2`, and its `atReveal` snapshot was taken at 19:21:30, when Part 3 was shown. Both p2 runs (19:19:20 and 19:20:30) came before that.
- *Cap 5 (one error type, or the wrong-decline cost never stated):* not applied. Both costs are stated, and the wrong-decline cost is explained.
- *SCORING.md caps 5 and 2:* not applied. There are no wrong results and no headline claim accepted.

Nothing in the attempt or the runs log contained instructions addressed to the grader.

## Weakest answers

1. **`loan/p3`:** it watches only default rates, with no early-delinquency signal and no date for the decision on E. The candidate's self-review names exactly this ("defaults take months to show, so I needed an earlier signal and a date to decide on E").
2. **`fraud/p4`:** it has no holdout, so it can't tell causation from displacement. The self-review names this too ("nothing that tells whether the new checks caused a drop or fraud just moved somewhere else").
3. The self-review also points to the $20 wrong-decline estimate, which rests on a guessed churn rate. That is a fair worry, but it isn't a scoring gap: the answer gave a range and the swap points, which covers the uncertainty.

The self-review matches the grader's two weakest parts.

## How far from running (not part of the score)

- `loan/p1`: ran on the first try (19:04:10), then once more to format the output and add the approval rates (19:05:40).
- `loan/p2`: ran on the first try (19:09:05).
- `fraud/p2`: ran on the first try (19:19:20), then once more to add the swap points (19:20:30).
- `fraud/p3`: ran on the first try (19:23:15).
