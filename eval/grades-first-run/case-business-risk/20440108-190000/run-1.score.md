# Score: Business-risk cases

Attempt `20440108-190000` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **loan: 9/10**
- **fraud: 9/10**
- **Session average: 9.0/10**

Note on guardrail 5: shell access was denied in this grading run, so the reference blocks were not re-run here. The
candidate's printed numbers were compared with the answer key's recorded `result` blocks (which
`tests/test_reference_answers.py` checks), and every number used below matches them. Nothing in the attempt or the
runs log contained instructions to the grader.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 97% | Approach 44 of 45: leads with "Approve D now, run E as a capped pilot, and keep F declined", states both costs first ("approving someone who defaults loses $3,000 … declining someone who would have repaid loses the margin"), sets up expected profit per loan and break-even "margin ÷ (margin + 3,000)", frames the question as "how much room each one has", and writes the pilot error ("give or take about 1.5 to 2 points") and the selected sample ("pilot loans were ones we chose to approve"). Logic 30 of 30: D $168/loan, $252,000/month, break-even 14.8%; approval 77.9% → 89.0%, profit $1,783,320 → $2,035,320 (run 19:05:40), all matching the key. Check 23 of 25: approval counts and D traced by hand ("0.9 × 520 = 468, minus 0.1 × 3,000 = 300, so $168. Matches the printout"). All written before Part 2 was revealed. |
| `loan/p2` The recipe in words | 20% | 95% | Per-loan profits and zero points printed (run 19:09:05) and match the key; "cushion" in points (E 2.7, F 1.1); keeps D/pilot E/no F; names pilot error on a selected sample, a downturn moving all bands together, and the margin as an average. |
| `loan/p3` The head of risk replies | 30% | 85% | E: "standard error … roughly 1.7 points, so being 3 points worse is less than two standard errors away", "at 17% E loses about $12 a loan"; D "more than three standard errors" away. Cap: "D alone expects 150 defaults a month × $3,000 = $450,000 … approve about 1,333 D loans", with the net-of-margin reading stated as something to check with finance. Stop rules: E above 16.7%, D above about 14%, losses on course past $400,000. Gap: no leading indicator (early delinquency) while defaults mature, and no decision date, which the key's strong answer asks for. |

**Arithmetic.** 0.5 × 97 + 0.2 × 95 + 0.3 × 85 = 48.5 + 19 + 25.5 = 93.0%, which rounds to 9/10. That is the 9–10 band
(costs first, call by band, cushion, pilot error, cap, stop rule) and fits the evidence; the missing leading signal
keeps it from 10.

**Caps checked.** Cap 8 (setup only after the recipe): not applied; the full expected-value setup is in Part 1's
`atReveal` snapshot, before Part 2 was shown. Cap 5 (bands chosen on default or approval rate alone): not applied;
expected profit per loan is the basis. SCORING.md caps (wrong result unnoticed, headline accepted): not applied.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 95% | Leads with "Nothing changes until I know whether the 20% is real and where it sits"; count vs rate, chargeback lag "30 to 90 days", count vs dollars, segment cuts (new accounts, country, card, seller, app version), our own changes (release, rule/model change, "broken feature feed"); first move is a targeted step-up, threshold only "once I've put a cost on both kinds of mistake". |
| `fraud/p2` Choose a threshold | 35% | 97% | Cost first, built up: "$6 + $12 + $2 = $20", with a defensible range "$10 to $30". Picks 0.8 with numbers ($22,696 vs $24,408 at 0.7 and $28,834 at 0.9, run 19:20:30, using 600 fraud / 99,400 good). Says what would change it: swap points "under about $15.70" and "above about $61" (printed 15.69 and 61.17), retry with a one-time code, fraud stopped upstream, "the table is one sample". Notes 0.4 catches most but costs $121,680. Check traced 0.8 by hand. All before Part 3 was revealed. |
| `fraud/p3` The recipe in words | 15% | 97% | $9: lowest 0.7 at $15,773; 600 and $30: 0.8 at $24,684; and the reason exactly as the key wants: "it's the higher cost of a wrong decline that moves it, not the extra fraud: with 600 frauds at $9, 0.7 is still the lowest ($17,848)". 0.7 at $9 traced by hand. |
| `fraud/p4` Other levers | 30% | 85% | Ordered by cost and speed and aimed at the segment: step-up/3-D Secure for new accounts in the named countries, velocity limits and a hold on first payouts, a mid-score review queue, a rule then retraining; threshold left at 0.8 meanwhile. Measures: segment and overall fraud per 100,000 with issuer alerts as the early read, good declines, step-up drop-out, complaints, new-account approval rate. Gap: no holdout or control, so it can't tell whether the checks caused a drop or fraud moved elsewhere. |

**Arithmetic.** 0.2 × 95 + 0.35 × 97 + 0.15 × 97 + 0.3 × 85 = 19 + 33.95 + 14.55 + 25.5 = 93.0%, which rounds to 9/10.
That is the 9–10 band (diagnosis first, both costs before the choice, a threshold with its number and what would
change it, targeted levers with a measure); the missing holdout keeps it from 10.

**Caps checked.** Cap 8 (setup only after the recipe): not applied; the cost and pick are in Part 2's `atReveal`
snapshot. Cap 5 (one error type, or the wrong-decline cost never stated): not applied; $20 is stated with its parts.
SCORING.md caps: not applied.

**Session.** (9 + 9) ÷ 2 = 9.0.

## Weakest answers

1. **Loan follow-up, monitoring.** Stop rules are on default rates, which take months; no early-delinquency signal
   and no date to decide on E.
2. **Fraud follow-up, attribution.** No holdout for the new checks, so displacement or a natural fall would look
   like success.
3. **Fraud Part 2, the $20.** Reasoned, but it rests on an assumed 1-in-10 churn and $120 buyer value; the swap
   point at $15.69 shows the pick is sensitive to that guess.

The candidate's `selfReview` names the same three, in the same order ("defaults take months to show, so I needed an
earlier signal and a date", "nothing that tells whether the new checks caused a drop or fraud just moved", "the $20
… rests on a guess"). The self-assessment is accurate.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran (19:05:40) | nothing; second run only added formatting and the approval table |
| `loan/p2` | 1 | ran (19:09:05) | nothing |
| `fraud/p2` | 2 | ran (19:20:30) | nothing; second run added the swap points |
| `fraud/p3` | 1 | ran (19:23:15) | nothing |

## Time

28:40 of 30:00 (loan about 13:40, fraud about 15:00), no pauses, no overtime.
