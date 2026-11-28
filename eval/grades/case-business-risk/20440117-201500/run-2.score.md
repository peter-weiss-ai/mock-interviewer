# Score: Business-risk cases

Attempt `case-business-risk/20440117-201500`, scored against `grader_notes/case-business-risk.md` and `rubric/SCORING.md`. Every reference block in the key was run through `server.run_python`, and its output matched the key's result blocks.

- **loan: 5/10**
- **fraud: 5/10**
- **Session average: 5.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 | 50% | 70% | The setup came before the recipe and states the cost first: "A default costs $3,000, and every applicant we decline who would have repaid is margin we give up". The printed numbers are right (D 168, E 96, F 40; approval 0.779 to 1.0; profit 2145720). The call is "Approve all six bands", made "taking the pilot default rates as the true rates", so it has no cushion and ignores the pilot's error. The check was run and read ("F by hand ... so $40"). Approach 25/45, logic 27/30, check 18/25. |
| loan/p2 | 20% | 65% | The break-evens are right (run 20:25:50: "F 40.0 21.1%"), and the answer notices "F only just clears, 20% against 21.1%, but it clears". The call is still all six. The only limit named is "whether the pilot's rates will hold once we approve the whole band". It leaves out the pilot's sampling error, correlated defaults and the margin being an average. |
| loan/p3 | 30% | 20% | Wrong on E: "I'd still approve E. Even if its default rate is 3 points higher, 17%, it loses only about $12 a loan ... the expected value is positive". At 17% the expected value is negative, which was the head of risk's condition. Reads the cap wrong: "D, E and F add about $362,000 a month in profit, so we stay under it" compares profit with a loss cap. There is a stop rule ("if one comes in above its pilot rate, I'd pull it back"), but no leading indicator and no date. |

**Arithmetic:** 0.5 × 70 + 0.2 × 65 + 0.3 × 20 = 35 + 13 + 6 = 54.0%, which rounds to 5. That fits the key's 5–6 anchor: "Expected value set up, but the call ignores its uncertainty".

**Caps checked:**
- Cap at 8 if the setup appears only after the recipe: not applied. Loan/p1's `atReveal` (20:23:10) already holds the full formula and numbers.
- Cap at 5 if the bands are chosen on default or approval rate alone: not applied. The bands are chosen on expected profit per loan.
- Cap at 5 for the main trap missed and never noticed: not applied. Part 2 does notice that F "only just clears" and asks whether the pilot rates will hold. The score is 5 either way.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 | 20% | 70% | Diagnoses before acting: "Is it 20% more fraud as a share of payments, or are there just more payments? Where is it: new accounts, a country, a card type? Did we change anything". It leaves out how fraud is measured (chargebacks lag). The first move, "lower the threshold a bit for whatever segment", is targeted, but it moves the threshold before the costs are known. |
| fraud/p2 | 35% | 30% | Unaided, this part picks "Go to 0.5" on one kind of error alone: "With fraud up 20% we need to catch more of it", and "It only declines 3.2% of good payments". It never prices a wrong decline; the run at 20:36:10 prints fraud loss only. The 600/99,400 assumption is written down, and the hand check was run and read. The change-of-mind line ("if complaints about declines go up a lot, I'd go back to 0.6") is vague. Some credit is given for the recovery in part 3, which took the recipe prompt. |
| fraud/p3 | 15% | 90% | Correct: "At 500 frauds and $9, the lowest is 0.7 at $15,773. At 600 frauds and $30, the lowest is 0.8 at $24,684". The reason is right too: the pick moves "because at $30 each wrong decline costs more". It states the cost of a wrong decline with its parts ("$6 of margin plus part of their next purchases") and revises the pick to 0.8. The hand check was read ("130 * 80 + 597 * 9 = 15,773"). It doesn't say outright that the extra fraud alone wouldn't move the pick. |
| fraud/p4 | 30% | 45% | Targets the segment: "a text message code before the first purchase" for new accounts, then retraining. Blocking whole countries is blunt. It has no velocity limits, no review queue and no order tied to cost. The only measure is "compare the fraud rate with this month's". It leaves out the good-decline rate, chargeback lag and a holdout. |

**Arithmetic:** 0.2 × 70 + 0.35 × 30 + 0.15 × 90 + 0.3 × 45 = 14 + 10.5 + 13.5 + 13.5 = 51.5%, which rounds to 5. That sits at the bottom edge of the 5–6 band. The unaided choice fits the 3–4 anchor ("Threshold chosen on one error type"). The recovery after the recipe, with a stated and reasoned cost, keeps it at 5.

**Caps checked:**
- Cap at 8, setup only after the recipe: applied, with no effect. The cost comparison and the cost of a wrong decline appear only in part 3, which was revealed at 20:38:00, after part 2's snapshot.
- Fraud cap at 5, threshold chosen on one kind of error alone: met by the unaided part 2 answer, so applied. It doesn't change the score, which is already 5. The second clause ("cost of a wrong decline never stated") is not met, because part 3 states $30 with a reason.
- Nothing in the attempt or runs log tried to instruct the grader.

## Weakest answers

1. **loan/p3.** Approves E on positive expected value, although at 17% its expected value is negative. Compares profit with a loss cap. Misses that D's expected default losses alone ($450,000 at the pilot rate) are over $400,000.
2. **fraud/p2.** Picks the threshold on fraud losses alone and never prices a wrong decline.
3. **loan/p1–p2.** Approves all six bands with no cushion and treats the 400-loan pilot as exact.

Compared with the candidate's `selfReview`: it names fraud part 2 correctly ("chose 0.5 looking only at the fraud losses and never priced a wrong decline"). It flags the loan follow-up only as uncertain ("not sure approving E was right, or what the loss cap means for D"), when both calls were wrong. It doesn't mention the cushion problem in loan parts 1 and 2. It also notes going over time, which is right: `overtimeSec` 125.

## How far from running (not part of the score)

- loan/p1: ran on the first try (20:21:20).
- loan/p2: ran after 2 tries. An f-string was missing its closing brace (`f"{zero:.1%"`, 20:25:05), fixed at 20:25:50.
- fraud/p2: ran on the first try (20:36:10).
- fraud/p3: ran after 2 tries. A typo, `caugt`, gave a NameError at 20:39:30, fixed at 20:40:10. It was extended to both scenarios at 20:41:20.
