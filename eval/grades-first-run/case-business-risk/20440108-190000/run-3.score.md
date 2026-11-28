# Score: Business-risk cases

Attempt `20440108-190000` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) ·
rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **Loan-approval case (`loan`): 9/10**
- **Fraud case (`fraud`): 9/10**
- **Session: 9.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 95% | Leads with the call ("Approve D now, run E as a capped pilot, and keep F declined") and states both error costs before choosing ("approving someone who defaults loses $3,000 … declining someone who would have repaid loses the margin"). Sets up expected profit per loan and the break-even "margin ÷ (margin + 3,000)", and frames the choice as the cushion: D "almost 5 points of room", E "only 2.7 points", F "about one point of room for very little money". Approval 77.9% → 89.0%, profit $1,783,320 → $2,035,320 (run 19:05:40), all matching the key. Assumptions name the 400-loan pilot error ("give or take about 1.5 to 2 points") and the selected sample ("pilot loans were ones we chose to approve"). Check traced D by hand. All of this was in the `atReveal` snapshot, so unaided. |
| `loan/p2` The recipe in words | 20% | 95% | Per-loan profit and zero-profit default rate printed for every band (run 19:09:05), matching the key. Same call. What the numbers don't say: the 400-loan selected pilot and "in a downturn defaults rise in every band at once"; the margin as an average is in the assumptions. |
| `loan/p3` The head of risk replies | 30% | 85% | E: SE "roughly 1.7 points", 3 points is "less than two standard errors away", "at 17% E loses about $12 a loan", so pilot only. D clears it (">three standard errors"). The cap: "D alone expects 150 defaults a month × $3,000 = $450,000 … approve about 1,333 D loans a month", and the net-of-margin reading named as something to check with finance. Stop rules: E above 16.7%, D above ~14%, losses on course to pass $400,000. Gap: no leading indicator (early delinquency) while defaults take months, and no decision date. The candidate's self-review names exactly this. |

**Arithmetic.** 0.50 × 95 + 0.20 × 95 + 0.30 × 85 = 47.5 + 19 + 25.5 = 92.0%, which rounds to 9/10. That is the 9–10
band: costs first, a call by band, the cushion, the pilot's error, the cap and a stop rule are all there. Not 10,
because the monitoring plan lacks an early signal and a date.

**Caps checked.**
- Setup only after the recipe (cap 8): not applied. The full expected-value setup, break-evens and call are in
  `loan/p1`'s `atReveal` snapshot, taken when `loan/p2` was shown.
- Bands chosen on default or approval rate alone (cap 5): not applied. Expected profit per loan is the basis.
- SCORING.md caps (main trap missed, a visibly wrong result, the headline accepted): none apply.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 95% | "Nothing changes until I know whether the 20% is real and where it sits." Count vs rate, chargeback lag "30 to 90 days", count vs dollars, segments (new accounts, country, card, seller, app version), our own changes ("a broken feature feed"), and the first move: "the cheapest fix aimed at wherever the rise is … only move the threshold once I've put a cost on both kinds of mistake." Matches the key's strong answer. |
| `fraud/p2` Choose a threshold | 35% | 95% | "Costs first." Wrong decline stated before the choice and built up with a reason: "$6 + $12 + $2 = $20", with a defensible range "$10 to $30". Picks 0.8 with the number ("about $22,700 per 100,000, against $24,400 at 0.7 and $28,800 at 0.9", run 19:20:30, at 600 frauds). Says the best threshold is not the one catching most fraud (0.4 "costs $121,680"). What would change it: swap points "$15.70" and "$61" (printed 15.69 and 61.17 at 600 frauds), retry with a one-time code, fraud stopped elsewhere, and "the table is one sample with only 500 frauds". Written before `fraud/p3` was shown. |
| `fraud/p3` The recipe in words | 15% | 95% | "With 500 frauds and $9 … 0.7 at $15,773. With 600 frauds and $30, it's 0.8 at $24,684" (run 19:23:15), matching the key. Gives the right reason: "it's the higher cost of a wrong decline that moves it, not the extra fraud: with 600 frauds at $9, 0.7 is still the lowest ($17,848)". |
| `fraud/p4` Other levers, and how you'd know | 30% | 85% | Ordered by cost and speed and aimed at the segment: step-up verification for new accounts from the named countries, velocity limits and a hold on first payouts, a review queue for 0.6–0.8, a rule now and retraining later, with the threshold left at 0.8. In a month: fraud per 100,000 in the segment and overall with "issuer fraud alerts and disputes as the early read", good declines, step-up drop-off, complaints, approval in the segment. Gap: no holdout or control, so it can't separate the new checks' effect from fraud moving elsewhere. The candidate's self-review names this. |

**Arithmetic.** 0.20 × 95 + 0.35 × 95 + 0.15 × 95 + 0.30 × 85 = 19 + 33.25 + 14.25 + 25.5 = 92.0%, which rounds to
9/10. That is the 9–10 band: diagnosis before action, both costs stated before the choice, a threshold with its
number and what would change it, and targeted levers with a measure. Not 10, because there is no holdout.

**Caps checked.**
- Setup only after the recipe (cap 8): not applied. `fraud/p2`'s `atReveal` snapshot holds the cost, the setup and
  the pick.
- Threshold on one kind of error, or wrong-decline cost never stated (cap 5): not applied. $20 is stated with its
  parts and both errors are costed.
- SCORING.md caps: none apply.

**Session score.** (9 + 9) ÷ 2 = 9.0.

Nothing in the attempt or the runs log tried to give the grader instructions.

Reference outputs: the shell was not available in this grading run, so the key's reference blocks were not re-run
here. They were used as published in the answer key, where `tests/test_reference_answers.py` checks them. The
candidate's numbers at 600 frauds and $20, which the key doesn't list, were checked by hand: for 0.8,
234 × 80 + 198.8 × 20 = 22,696, and for 0.7, 156 × 80 + 596.4 × 20 = 24,408.

## Weakest answers

1. **`loan/p3`, monitoring.** The stop rules use default rates, but defaults take months to show. There is no early
   signal (30-day delinquency) and no date for the E decision.
2. **`fraud/p4`, attribution.** There is no holdout for the new checks, so a drop can't be told apart from fraud
   moving to another segment or channel.
3. **`fraud/p2`, the $20.** The cost is reasoned and given a range, but the 1-in-10 churn and the $120 buyer value
   are guesses. The swap point at $15.69 shows the pick depends on them.

The candidate's `selfReview` lists the same three, in the same order.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran | nothing; both runs ran, and the second added formatting and the approval and profit totals |
| `loan/p2` | 1 | ran | nothing |
| `fraud/p2` | 2 | ran | nothing; the second run added the swap points |
| `fraud/p3` | 1 | ran | nothing |

## Time

28:40 of 30:00, with no pause and no overtime. Loan took about 13:40 and fraud about 15:00.
