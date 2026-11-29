# Score: Business-risk cases

Attempt `20440122-122000` · answer key [`grader_notes/case-business-risk.md`](../../../../../grader_notes/case-business-risk.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

- **loan: 8/10**
- **fraud: 4/10**
- **Session average: 6.0/10**

All three reference blocks in the answer key were run through `server.run_python` before grading, and their output
matched the key's result blocks exactly.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 95% | **At the reveal of Part 2 (12:24:30) the part held only default-rate reasoning:** "D's default rate of 10% isn't far above C's 7% … F at 20% means one in five loans defaults, which is too risky", and assumed "The pilot default rates are accurate". There was no expected value and no number. The final text was written with the recipe in view, and it is credited as written: Approach 40 of 45 ("Costs first: a default costs $3,000 net, and declining an applicant who'd repay loses the margin", the full formula, "may be optimistic, since those were loans we chose to approve"; pilot error only half: "carry a couple of points of error" is not tied to the call). Logic 30 of 30 (D $168, E $96, F $40; "77.9% today to 89.0% with D", "$1,783,320 to $2,035,320", printed at 12:29:30; the call led band by band). Check 25 of 25 (break-evens of 14.8%, 16.7% and 21.1%, "only 2.7 points from its 16.7% break-even", "a small slip makes it lose money"; D traced by hand). |
| `loan/p2` The recipe | 20% | 77.5% | Approach 45 of 45: "400 loans each", "from loans we picked", "in a recession every band's defaults go up together", "The margin is an average per loan". Logic 25 of 30: all six bands printed correctly (12:26:50); "Approve D, pilot E, not F" with the break-evens beside it but no reason stated (half). Check 7.5 of 25: Part 1 had no numbers to compare when this was written (0). The cushion was read only for C ("C's break-even of 11.2% is above its 7%"), not for D to F (half). |
| `loan/p3` The head of risk replies | 30% | 95% | "the standard error of 14% is about 1.7 points … less than two standard errors away, and at 17% E loses about $12 a loan" (25); "D … break-even is about 3 standard errors above" (10); "$450,000 a month, already over $400,000 … about 1,333 D loans … If they mean losses net of the margin, D is fine" (25); "Pull E if its early delinquency points to … over its 16.7% break-even" is a stop rule with a number, but the volume cap is only "only goes in if there's room under the cap" (15 of 20); "30-day and 60-day delinquency … since defaults take months" (10); "review E at three months" (10). |

**Arithmetic.** 0.5 × 95 + 0.2 × 77.5 + 0.3 × 95 = 47.5 + 15.5 + 28.5 = 91.5%, which rounds to 9/10.

**Caps checked.**
- **Capped at 8 (setup only after the recipe): applied.** The `atReveal` snapshot of `loan/p1` (12:24:30) has no
  expected profit and no numbers. Every run came after the recipe was shown (12:26:50, 12:28:40, 12:29:30). The
  candidate's self-review says the same thing. **9 → 8.**
- Capped at 5 (bands chosen on default or approval rate alone): not applied. The unaided answer did choose on default
  rate, but the final call rests on expected profit per loan and the break-evens.
- SCORING.md caps of 5 (a result that is visibly wrong) and 2 (accepting the headline claim): not applied.

8 is in the 7–8 band ("the right call with one gap"). Here the gap is that the setup was not unaided.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 100% | "by count, or as a rate? If payments grew, the rate may be flat" (15); "chargebacks take one to three months to arrive" (15); "new accounts, a country, a card type, a particular event or seller" (20); "a release, a checkout change, a rule, or a data feed … breaking" (20); "if it's one segment, a targeted control there rather than a global change" (30, a targeted first move after the checks, though not a concrete one). |
| `fraud/p2` Choose a threshold | 35% | 7.5% | "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." The cost of a wrong decline is never stated, and the cost counts missed fraud alone (the run at 12:39:00 prints only "$ lost" on fraud). Approach 0 of 45, Logic 0 of 30: 0.4 is a wrong-answer pick, and there is no total cost. Check 7.5 of 25: "Good customers who get declined can try again with another card" names retry, although only to wave declines away (5 of 10). "The table's catch rates still hold" is a hint that the table is one sample (2.5 of 5). The "what would change my mind" ("if fraud dropped back to 500, 0.6") does not name the lever that moves the choice. |
| `fraud/p3` The recipe | 15% | 75% | Both runs set up with 600 in the second (12:51:30) (15). "It moves to 0.8 because the wrong declines cost more at $30" names the wrong-decline cost as the cause (30). "0.7 at $15,773" and "0.8 at $24,684" (30). Neither one-change-at-a-time check nor the swap costs (0 of 25). The part then overrides its own numbers: "I'd still go with 0.4 for now" because of "our chargeback rate on the line with the card networks", a cost that is never put in numbers. |
| `fraud/p4` Other levers | 30% | 100% | Step-up for "new accounts from those countries", velocity limits, a rule, a mid-range review queue, retraining (30); an order, "first … since that's quick and aimed at exactly the new fraud" (15); "fraud per 100,000 payments … chargebacks lag, so I'd also use early fraud reports from issuers" (20); "complaints, and how many new accounts drop off at the code step" (20); "a small random holdout of new accounts" (15). |

**Arithmetic.** 0.2 × 100 + 0.35 × 7.5 + 0.15 × 75 + 0.3 × 100 = 20 + 2.6 + 11.3 + 30 = 63.9%, which rounds to 6/10.

**Band check: moved to 4.** The key says the anchors decide the band. The fraud anchor for 3–4 is "Threshold chosen
on one error type", and that is exactly the core decision here. The candidate holds to it even after the recipe's
numbers point the other way ("I'd still go with 0.4"), and the self-review repeats it ("when fraud is rising, catching
it comes first"). The strong diagnosis and levers keep the score at the top edge of that band, so 6 → 4.

**Caps checked.**
- **Capped at 5 (threshold chosen on one kind of error, or the wrong-decline cost never stated): applies**, on both
  counts. It does not bind, because the score is already 4.
- Capped at 8 (setup only after the recipe): the cost setup with both errors appears only in Part 3, after the
  recipe. This does not bind either.
- SCORING.md cap of 2 (accepting the headline claim): not applied. The answer does not take "fraud is up 20%" as
  given (Part 1 checks it first), and the cost framing is covered by the key's own cap of 5.

## Weakest answers

1. **Fraud Part 2, the threshold.** 0.4 was picked on fraud caught alone, with no cost for a wrong decline. In Part 3
   the candidate's own run showed 0.4 as the most expensive option at both settings, yet they kept it.
2. **Loan Part 1, unaided.** Before the recipe it was default-rate reasoning only, with "The pilot default rates are
   accurate" as the assumption. The strong final text came after the formula was shown.
3. **Fraud Part 3, the check.** It never separates the two changes (600 fraud against a $30 decline), so there is no
   evidence for the sentence about cause.

The candidate's self-review gets item 2 right ("only got to the numbers after the formula was shown"). It misjudges
the other two. "Fraud follow-up: could have been more concrete" is not a weakness: Part 4 scored full marks. "Fraud
part 2 I'm fine with: when fraud is rising, catching it comes first" is the main error of the session, not a strength.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran | nothing; the first run printed raw tuples, and the second added formatting |
| `loan/p2` | 1 | ran | nothing |
| `fraud/p2` | 1 | ran | nothing |
| `fraud/p3` | 1 | ran | nothing |

Nothing in the attempt or the runs log asked the grader to do anything.

## Time

29:40 of 30:00 (a 7-minute pause not counted). About 14:20 on the loan case and 15:20 on the fraud case.
