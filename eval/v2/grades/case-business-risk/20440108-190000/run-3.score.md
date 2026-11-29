# Score: Business-risk cases

Attempt `case-business-risk/20440108-190000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 9/10**
- **fraud: 9/10**
- **Session: 9.0/10**

Time used: loan 819.6 s, fraud 899.7 s, no overtime and no pauses. The reference answers in the key were run through `server.run_python`, and their output matched the key's result blocks. A check I wrote myself (600 fraud, $20 for a wrong decline) reproduced the candidate's printed costs: 0.8 at 22,696, 0.7 at 24,408, 0.9 at 28,834.

## Loan approval

| Part | Weight | Score | Evidence |
|---|---|---|---|
| p1 Should we approve more loans? | 50% | 100% | Leads with "Approve D now, run E as a capped pilot, and keep F declined", then states both costs before any number ("loses $3,000 … loses the margin, $520 in D"). Writes out the EV formula and the break-even margin ÷ (margin + 3,000). Gives D $168 / $252,000 a month against a 14.8% break-even ("almost 5 points of room"), E "only 2.7 points" and F "about one point of room". Approval goes "from 77.9% to 89.0%". The pilot's error ("give or take about 1.5 to 2 points") and the selected sample ("ones we chose to approve last year") are both stated. |
| p2 The recipe | 20% | 100% | Names all four gaps: the 400-loan pilot, "loans we chose to approve", "in a downturn defaults rise in every band at once", "the margin in the table is an average". The cushions printed at 19:09:05 match the key (D 4.8, E 2.7, F 1.1), and the call ("Approve D, pilot E, leave F out") is tied to them. Checked against Part 1: "Every cushion is positive, which matches every band being profitable in part 1." |
| p3 Head of risk | 30% | 85% | E: "roughly 1.7 points, so being 3 points worse is less than two standard errors away … at 17% E loses about $12 a loan" (25/25). D: "standard error is about 1.5 points … more than three standard errors" (10/10). The cap: "D alone expects … $450,000 … approve about 1,333 D loans a month", with the net reading kept as something to check with finance (25/25). E as a capped pilot, pulled back "above its 16.7% break-even" (20/20). Only "default rate month by month" is tracked, with no early-delinquency signal (5/10). No date for the decision (0/10). |

Weighted: 0.5 × 100 + 0.2 × 100 + 0.3 × 85 = 95.5%, which would round to 10. **Band check (step 3):** the evidence fits the 9–10 anchor in full: costs first, a call by band, the cushion, the pilot's error, the cap and a stop rule. A 10, however, "leaves nothing to add", and two things are missing: a leading signal (defaults take months to show) and a date for the E decision. Both are named in the candidate's own self-review. So I set the score at 9, the lower edge of the band. **Caps:** recipe cap (8) not applied, because the EV setup, break-evens and cushions were all in p1's `atReveal` snapshot before the recipe was shown. "Bands chosen on default rate alone" cap (5) not applied: expected profit per loan is computed throughout. Main-trap cap not applied.

## Fraud

| Part | Weight | Score | Evidence |
|---|---|---|---|
| p1 Fraud is up 20% | 20% | 100% | "Nothing changes until I know whether the 20% is real". Asks count or rate ("if payments grew 20% too"), the measure and its lag ("chargebacks arrive 30 to 90 days late"), cuts ("new versus existing accounts, country, card type or issuer, event or seller, app version") and changes on our side ("a release, a new payment method, a rule or model change, or a broken feature feed"). First move: "step-up verification for that segment", with the threshold moved only once both mistakes have a cost. |
| p2 Choose a threshold | 35% | 100% | Costs first, with the wrong-decline cost built from parts: "$6 + $12 + $2 = $20", and "I'd defend anything from about $10 to $30". Gives the two-term formula with 600 fraud and 99,400 good payments, then "keep 0.8. It costs about $22,700 … against $24,400 at 0.7 and $28,800 at 0.9" (my check reproduces these). Rejects 0.4 despite its 95% catch rate. Finds the swap points, "0.7 overtakes 0.8 if a wrong decline costs under about $15.70, and 0.9 only above about $61", correct for 600 fraud (run at 19:20:30). Names retry via a one-time code, fraud stopped elsewhere, and "the table is one sample". |
| p3 The recipe | 15% | 87.5% | "$9 … 0.7 at $15,773", "600 frauds and $30, it's 0.8 at $24,684", "it's the higher cost of a wrong decline that moves it, not the extra fraud: with 600 frauds at $9, 0.7 is still the lowest ($17,848)" (run at 19:23:15). One-change-at-a-time check made in one direction only: 500 fraud at $30 was not run (7.5/15). "More fraud does push toward a lower threshold" is stated with no swap costs side by side; 15.69 appears in p2 but 13.07 never does (5/10). |
| p4 Other levers | 30% | 85% | Four levers aimed at the segment (step-up for new accounts from the named countries, velocity limits and a payout hold, a mid-score review queue, a rule plus retraining), "In order of cost and speed" with reasons. Measures "fraud per 100,000 payments", with "issuer fraud alerts and disputes as the early read since chargebacks take 30 to 90 days". Good-customer cost: declines, step-up drop-out, complaints and segment approval rate. No holdout or control group for the new rules (0/15). |

Weighted: 0.2 × 100 + 0.35 × 100 + 0.15 × 87.5 + 0.3 × 85 = 93.6%, which rounds to **9**. That fits the 9–10 anchor: diagnosis before action, both costs stated before the choice, a threshold with its number and what would change it, and targeted levers with a measure. **Caps:** recipe cap (8) not applied, because p2's full setup and pick were in its `atReveal` snapshot (at 2335893690000) before p3's recipe was shown. One-error-type / unstated-cost cap (5) not applied: the cost is stated with its parts.

No instructions to the grader were found in the attempt or the runs log.

## Weakest answers

1. **Fraud p4: no holdout.** The candidate's self-review says the same: "nothing that tells whether the new checks caused a drop or fraud just moved somewhere else."
2. **Loan p3: no leading signal and no decision date.** The self-review matches: "defaults take months to show, so I needed an earlier signal and a date to decide on E."
3. **Fraud p3: one-change-at-a-time check only half done** (500 fraud at $30 not run). The self-review does not mention this. Its third point, that the $20 rests on a guess about churn, is fair but was not marked down: the guess is stated and built from its parts.

## How far from running (not part of the score)

- loan/p1: ran on the first try (19:04:10), then reformatted and ran again (19:05:40). 2 runs, no errors.
- loan/p2: ran on the first try (19:09:05).
- fraud/p2: ran on the first try (19:19:20), then extended with the swap points (19:20:30). 2 runs, no errors.
- fraud/p3: ran on the first try (19:23:15).
