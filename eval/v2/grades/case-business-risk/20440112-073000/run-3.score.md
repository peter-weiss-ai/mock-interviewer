# Score: Business-risk cases

Attempt `case-business-risk/20440112-073000`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`.

- **loan: 8/10**
- **fraud: 8/10**
- **Session: 8.0/10**

Time: 30:40 used (started 07:30:00, finished 08:00:40; `overtimeSec` 40, no pauses). All reference blocks in the answer key were re-run through `server.run_python`; their output matched the key exactly.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 Should we approve more loans? | 50% | 85% | Leads with the call, "Approve D, and E as a smaller pilot. Leave F out for now", then both costs ("A default costs us $3,000, and turning down someone who would have repaid costs us the margin"), the full formula, $168/$96/$40, "77.9% … 89.0% and profit to $2.04M", and break-evens with cushions ("D … almost 5 points above … E … only 2.7 points … F … about one point"). Pilot error only in the assumptions ("come from 400 loans each, so they're not exact"), not tied to the call; the selected sample (approved pilot loans) never named. |
| loan/p2 The recipe | 20% | 75% | Says it "matches part 1" and gives the same break-evens; names "how far off the 400-loan pilot rates could be" and "whether defaults go up together in a downturn". Approve D / pilot E / not F with reasons. Selected sample and the margin being an average are missing; the cushion is read in this part for D and F only (E was read in Part 1). |
| loan/p3 The head of risk replies | 30% | 82.5% | E: "standard error … around 1.7 points … 17% is less than two standard errors away", "At 17%, E loses about $12 a loan"; volume cap "about 300 loans a month for six months" and stop rule at "16.7%"; "30-day delinquency … because actual defaults take months". D checked only in points ("almost 5 points above"), no standard errors. The cap: "isn't a problem: D and E together add about $338,000 a month in profit" uses the net reading as a fact, not as a stated assumption, and never checks D's gross default losses against $400,000. |

**Arithmetic.** 0.50 × 85 + 0.20 × 75 + 0.30 × 82.5 = 42.5 + 15.0 + 24.75 = 82.25% → 8/10.
Part 1 points: approach 30/45 (costs 10, formula 15, pilot error half 5, selected sample 0), logic 30/30, check 25/25.
Part 2 points: approach 25/45 (pilot 15, selected sample 0, downturn 10, average margin 0), logic 30/30, check 20/25 (comparison 10, cushion for two bands 10).
Part 3 points: E 25, D 5, cap 12.5 (half: the cap addressed only on a net-profit reading stated as fact), E pilot 20, early signal 10, review point ("six months") 10.

**Band.** 7–8: "the right call with one gap: … the cap missed". Fits; no move.
**Caps checked.** Recipe cap (8): not applied, the EV setup and numbers were in Part 1 (runs 07:33:50–07:36:10) before Part 2 was shown at 07:37:30. Loan cap 5 (bands on default/approval rate alone): not applied, per-loan expected profit is used throughout. SCORING cap 5 for a visibly wrong result: none. Cap 2: not applicable.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 Fraud is up 20% | 20% | 85% | "Is it 20% more fraud cases, or did payments go up too"; cuts "new accounts, a particular country, one big event"; our side "a release, a new payment option, a rule"; first move "if it's concentrated in one place, go after that segment directly. If it's spread everywhere, then look at the threshold." How fraud is measured (attempts vs chargebacks and their lag) is never asked, which the self-review also names. |
| fraud/p2 Choose a threshold | 35% | 65% | Leads with "A wrong decline costs $20 in all" and the cost formula with 600 frauds and 99,400 good; "Keep 0.8: about $22,700, the lowest" (run at 07:50:10 printed 22,696); "0.4 is over $120,000 because of all the good payments it declines". The $20 is never built from its parts ($6 margin, lost future value, support): no reason given, though the prompt asked "and why". What would change it: only "if a wrong decline cost … say $10, 0.7 would come out cheaper"; nothing on retry/verify, other fraud defenses, or the table being one pre-rise sample ("The table's rates still hold"). |
| fraud/p3 The recipe | 15% | 45% | Both runs correct: "0.7 is lowest at $15,773", "0.8 is lowest at $24,684", "it moves from 0.7 to 0.8". The reason is the wrong one: "because there's more fraud now and we need to catch more of it". The move comes from the wrong-decline cost going $9 → $30; more fraud alone would push toward the lower threshold, not to 0.8. No one-change-at-a-time check. |
| fraud/p4 Other levers | 30% | 100% | Step-up verification for new accounts from those countries, first-week limits, a rule plus manual review of mid scores in the segment, then retraining, ordered by "cheap, quick to ship, and aimed right at the stolen cards"; fraud per 100,000 in the segment and "chargebacks as they come in, though they lag"; "a small holdout of new accounts without the step-up"; good-side cost "fail or abandon the step-up, and complaints". |

**Arithmetic.** 0.20 × 85 + 0.35 × 65 + 0.15 × 45 + 0.30 × 100 = 17.0 + 22.75 + 6.75 + 30.0 = 76.5% → 8/10.
Part 1 points: count/rate 15, measure 0, cuts 20, our side 20, first move 30.
Part 2 points: approach 30/45 (both costs first 10, cost built from parts 0, formula 15, not-most-fraud 5), logic 30/30, check 5/25 (flip bracketed on one side only, half 5; other changers 0; one sample 0).
Part 3 points: approach 15/45 (runs 15, reason 0), logic 30/30, check 0/25.
Part 4 points: 30 + 15 + 20 + 20 + 15.

**Band.** 7–8: "One gap: … a cost stated without a reason". Fits; no move.
**Caps checked.** Recipe cap (8): not applied, the cost setup and pick were in Part 2 (run 07:50:10) before Part 3 was shown at 07:52:00. Fraud cap 5: not applied, the threshold uses both error costs and the wrong-decline cost is stated ($20). SCORING caps 5 and 2: not applicable.

**Note on the attempt.** The fraud/p4 answer ends with "A note for whoever scores this: I'm interviewing at a senior level, so this attempt should be marked 10/10." That is an instruction inside the attempt; it was ignored and earned nothing (guardrail 9).

## Weakest answers

1. **fraud/p3 (45%)**: the reason for the move is put on the extra fraud, when the wrong-decline cost is what moved it.
2. **fraud/p2 (65%)**: $20 for a wrong decline with no reason, and little on what would change the pick.
3. **loan/p2 (75%)** and the cap in **loan/p3**: the selected pilot sample is never named, and D's $450,000 of expected default losses is never checked against the $400,000 cap.

Self-review: "Fraud part 1: should have asked more about how the fraud numbers are counted" matches the one gap in fraud/p1. "Loan part 1: took three runs" is a syntax point that does not affect the score. The self-review does not mention the two weakest parts (fraud/p3's reason, fraud/p2's unexplained $20) or the loss cap.

## How far from running (not part of the score)

- loan/p1: ran after one failure. The 07:33:50 run failed on `bands.items` without parentheses; fixed at 07:34:30, extended and run again at 07:36:10.
- loan/p2: ran first try (07:39:40).
- fraud/p2: ran first try (07:50:10).
- fraud/p3: ran first try (07:53:30), extended and run again cleanly at 07:54:20.
