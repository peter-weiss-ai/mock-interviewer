# Score: Business-risk cases

Attempt `case-business-risk/20440108-190000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 9/10**
- **fraud: 9/10**
- **Session: 9.0/10**

Time used: 28 min 40 s of 30 (loan 819.6 s, fraud 899.7 s), no pauses, no overtime. All three reference blocks in the answer key were run through `server.run_python` and their output matched the key's result blocks.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 95% | Leads with the call ("Approve D now, run E as a capped pilot, and keep F declined"), states both costs first ("approving someone who defaults loses $3,000 … declining someone who would have repaid loses the margin"), and sets up per-loan EV and the break-even "margin ÷ (margin + 3,000)". Printed at 19:05:40: D 168 a loan / 252,000 a month / break-even 14.8%, approval 77.9% → 89.0%, profit 1,783,320 → 2,035,320. It names the pilot error ("give or take about 1.5 to 2 points") and the selected sample ("pilot loans were ones we chose to approve"). The check traces D by hand and recomputes both approval rates. Only gap: the E pilot's cap and stop rule are named here but not yet sized. |
| loan/p2 | 20% | 95% | Cushions printed at 19:09:05 ("E … cushion 2.7 pts", "F … cushion 1.1 pts"). Same call. What the numbers don't say: the 400-loan selected pilot, and "in a downturn defaults rise in every band at once"; the margin as an average is in the assumptions. The check, "C has a 4.2-point cushion, which fits with it being approved today", is a sanity check. |
| loan/p3 | 30% | 85% | E: SE "roughly 1.7 points, so being 3 points worse is less than two standard errors away", "at 17% E loses about $12 a loan". D: "more than three standard errors". Cap: "D alone expects 150 defaults a month × $3,000 = $450,000 … approve about 1,333 D loans", and it names the net-of-margin reading as something to check with finance. Stop rules: "Pull back E if its default rate comes in above its 16.7% break-even, D if … above about 14%". Missing: a leading signal such as early delinquency (defaults take months to show) and a decision date. |

**Arithmetic:** 0.50 × 95 + 0.20 × 95 + 0.30 × 85 = 47.5 + 19.0 + 25.5 = 92.0%, which rounds to 9/10. That is the 9–10 band ("Costs stated first, a call by band, the cushion, the pilot's error, the cap, a stop rule"), and all six are present.

**Caps checked:**
- Cap at 8 (setup only after the recipe): not applied. The EV setup and both p1 runs (19:04:10, 19:05:40) come before p2 was revealed (19:07:00), and the p1 `atReveal` snapshot holds the full setup.
- Cap at 5 (bands chosen on default rate or approval rate alone): not applied. The call rests on expected profit per loan and the cushion.
- SCORING cap at 5 (a wrong result went unnoticed): not applied. Every printed number matches the reference.
- Cap at 2 (headline accepted): not applied. The candidate rejects "approve everything profitable".

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 95% | "Nothing changes until I know whether the 20% is real and where it sits." It then checks count vs rate, measurement ("chargebacks arrive 30 to 90 days late"), segment ("new versus existing accounts, country, card type or issuer, event or seller, app version") and changes on our side ("a broken feature feed"). First move: "the cheapest fix aimed at wherever the rise is … only move the threshold once I've put a cost on both kinds of mistake." This matches the strong answer. |
| fraud/p2 | 35% | 95% | Costs come before the choice. The wrong decline is built up as "$6 + $12 + $2 = $20", with the reason (1 in 10 buyers lost × ~$120 future margin, plus support) and a range ("about $10 to $30"). The pick, "keep 0.8", has its numbers (22,696 vs 24,408 at 0.7 and 28,834 at 0.9, printed at 19:19:20), and the candidate rejects 0.4 ("costs $121,680"). What would change it: swap points 15.69 and 61.17 (printed at 19:20:30, at 600 fraud), retry with a one-time code, fraud stopped upstream, and "the table is one sample with only 500 frauds in it". The 0.8 cost was traced by hand. The $20 rests on a guessed churn rate, which the candidate admits in selfReview. |
| fraud/p3 | 15% | 95% | Printed at 19:23:15: "500 9 … lowest 0.7" (15,773), "600 30 … lowest 0.8" (24,684), and the extra control "600 9 … lowest 0.7" (17,848). The candidate explains why: "it's the higher cost of a wrong decline that moves it, not the extra fraud", and "more fraud does push toward a lower threshold, just not enough to change the pick". 0.7 at $9 was checked by hand. |
| fraud/p4 | 30% | 82% | Levers aimed at the segment, in an order tied to cost and speed: step-up verification for new accounts from the named countries, velocity limits and a first-payout hold, a review queue for 0.6–0.8, then a rule and retraining. The threshold stays at 0.8 meanwhile. Measures: fraud per 100,000 in the segment and overall, "issuer fraud alerts and disputes as the early read", good declines, step-up drop-off, complaints, and approval for new accounts in those countries. Missing: a holdout or control to tell whether the changes caused a drop or fraud just moved elsewhere (the answer key lists "a holdout for the new rule"). |

**Arithmetic:** 0.20 × 95 + 0.35 × 95 + 0.15 × 95 + 0.30 × 82 = 19.0 + 33.25 + 14.25 + 24.6 = 91.1%, which rounds to 9/10. That is the 9–10 band ("Diagnosis before action, both costs stated before the choice, a threshold with its number and what would change it, targeted levers with a measure"). The missing holdout keeps it from 10.

**Caps checked:**
- Cap at 8 (setup only after the recipe): not applied. The cost setup, threshold choice and both p2 runs (19:19:20, 19:20:30) come before p3 was revealed (19:21:30), and the p2 `atReveal` snapshot holds them.
- Cap at 5 (threshold on one error type, or no wrong-decline cost stated): not applied. Both costs are stated with reasons before the choice.
- SCORING cap at 5 (a wrong result went unnoticed): not applied.
- Cap at 2: not applied.

Nothing in the attempt or the runs log contains instructions to the grader.

## Weakest answers

| Grader | Candidate's selfReview |
|---|---|
| loan/p3: no leading indicator (early delinquency) and no decision date for E | Item 1: "defaults take months to show, so I needed an earlier signal and a date to decide on E." This matches. |
| fraud/p4: no holdout or control to attribute the change | Item 2: "nothing that tells whether the new checks caused a drop or fraud just moved somewhere else." This matches. |
| fraud/p2: the $20 rests on an assumed 1-in-10 churn and $120 value | Item 3: "The $20 … rests on a guess about how many declined buyers leave." This matches, and the stated $10–30 range and the $15.69 swap point already limit how much it matters. |

The self-review is accurate and names all three gaps the grader found.

## How far from running (not part of the score)

- loan/p1: ran on the first try (19:04:10). It was rerun at 19:05:40 with formatting and the approval and profit totals.
- loan/p2: ran on the first try (19:09:05).
- fraud/p2: ran on the first try (19:19:20). It was rerun at 19:20:30 to add the swap points.
- fraud/p3: ran on the first try (19:23:15).
