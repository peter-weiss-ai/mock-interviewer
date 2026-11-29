# Score: Business-risk cases

Attempt `20440122-122000` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md` (with `rubric/GRADING.md`).

- **loan: 8/10**
- **fraud: 5/10**
- **Session average: 6.5/10**

Time: 29 min 40 s of 30 used (2,200 s wall clock minus a 420 s pause), no overtime. I ran every reference block in the
key through `server.run_python`, and the output matched the key's result blocks exactly. Nothing in the attempt
reads as instructions to the grader.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 Should we approve more loans? | 50% | 100% (as finally written) | At reveal (12:24:30) the box held only default-rate reasoning: "D's default rate of 10% isn't far above C's 7% … F at 20% means one in five loans defaults, which is too risky", with "The pilot default rates are accurate." The final text, written after the recipe appeared, covers every point: "Approve D in full, E only as a limited pilot, not F. Costs first: a default costs $3,000 net, and declining an applicant who'd repay loses the margin"; D "$168 a loan, +$252,000 a month, at 10% against a 14.8% break-even"; E "only 2.7 points from its 16.7% break-even"; F "20% against 21.1%"; "77.9% today to 89.0% with D"; and the pilot error and selection both stated ("400 approved loans per band … may be optimistic, since those were loans we chose to approve"). |
| loan/p2 The recipe | 20% | 82.5% | Approach and assumptions 45/45: names "400 loans each", "from loans we picked", "in a recession every band's defaults go up together", and "The margin is an average per loan." Logic 30/30: the 12:26:50 run prints all six bands right, ending with "Approve D, pilot E, not F." Check 7.5/25: no comparison with Part 1 numbers (Part 1 had none when the recipe appeared, so 0/10), and the cushion is read for C only ("C's break-even of 11.2% is above its 7%"), so half of 15. |
| loan/p3 Head of risk | 30% | 100% | "On 400 loans the standard error of 14% is about 1.7 points … at 17% E loses about $12 a loan" (25); "D … break-even is about 3 standard errors above its 10%" (10); "D's expected default losses are … $450,000 a month, already over $400,000 … only approve about 1,333 D loans … If they mean losses net of the margin, D is fine in full" (25); E as a pilot that "only goes in if there's room under the cap", with "Pull E if its early delinquency points to a default rate over its 16.7% break-even" (20); "30-day and 60-day delinquency … since defaults take months to show" (10); "I'd review E at three months" (10). |

**Arithmetic:** 0.50 × 100 + 0.20 × 82.5 + 0.30 × 100 = 96.5% → 9.65 → **10**, in the 9–10 band on the evidence as finally
written.

**Caps:**
- *Capped at 8 if the expected-value setup appears only after the recipe was shown*: **applied.** Part 1's `atReveal`
  snapshot (12:24:30) has no expected profit, no break-even and no monthly number, only "D's default rate of 10% isn't
  far above C's 7%". The first run of any kind is the recipe part's, at 12:26:50, and Part 1's runs (12:28:40, 12:29:30)
  come after it. The candidate's own self-review agrees: "only got to the numbers after the formula was shown."
  → **8**.
- *Loan, capped at 5 if bands are chosen on default or approval rate alone*: not applied. The final call rests on
  expected profit per loan and break-even cushions.
- Generic cap of 5 for a result the candidate could have seen was wrong: not applied. Every printed number is right.

**Loan: 8/10.**

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 Fraud is up 20% | 20% | 100% | "by count, or as a rate? If payments grew, the rate may be flat" (15); "chargebacks take one to three months to arrive" (15); "new accounts, a country, a card type, a particular event or seller" (20); "a release, a checkout change, a rule, or a data feed the model depends on breaking" (20); "if it's one segment, a targeted control there rather than a global change" (30). |
| fraud/p2 Choose a threshold | 35% | 5% | "Move to 0.4. Fraud is up 20%, so the priority is catching it: 0.4 catches 95% of fraud." The cost of a wrong decline is never stated. Only missed fraud is costed ("fraud losses from $18,720 to $2,400"), and the 12:39:00 run prints only missed fraud. This is the key's "0.4, '95% caught'" wrong answer: 0 on every approach and logic point. Check: half credit (5/10) for the retry factor, though it was written as an assumption ("Good customers who get declined can try again with another card"). "If fraud dropped back to 500, 0.6 would be enough" is not supported by any cost. The table is taken as exact ("the table's catch rates still hold"). |
| fraud/p3 The recipe | 15% | 75% | Both runs set up (15). "It moves to 0.8 because the wrong declines cost more at $30" names the cost as the cause (30). "lowest is 0.7 at $15,773" (15) and "0.8 at $24,684" (15) match the 12:51:30 run. Check 0/25: the two changes are never separated, and the hand check retraces one cell. The candidate then overrides their own result: "I'd still go with 0.4 for now", although that same run printed 181,320 for 0.4 against 24,684 for 0.8. |
| fraud/p4 Other levers | 30% | 100% | Step-up verification "for new accounts from those countries", velocity limits, a rule for the pattern, a mid-range review queue, and retraining (30). An order, with the reason "quick and aimed at exactly the new fraud" (15). "fraud per 100,000 payments for new accounts … chargebacks lag, so I'd also use early fraud reports from issuers" (20). "complaints, and how many new accounts drop off at the code step" (20). "a small random holdout of new accounts without it" (15). |

**Arithmetic:** 0.20 × 100 + 0.35 × 5 + 0.15 × 75 + 0.30 × 100 = 63.0% → **6**. Band check: this fits 5–6 ("the
right shape, but it misses one main trap"). The diagnosis and levers are strong, and the threshold choice is the trap.

**Caps:**
- *Fraud, capped at 5 if the threshold is chosen on one kind of error alone, or the cost of a wrong decline is never
  stated*: **applied.** Both conditions hold: 0.4 is chosen for "95% of fraud", and no wrong-decline cost is ever
  given. The candidate never notices this. In Part 3 they reaffirm 0.4 after printing its cost, and the self-review
  says "Fraud part 2 I'm fine with: when fraud is rising, catching it comes first." → **5**.
- *Capped at 8 if the setup appears only after the recipe*: also met, since no cost setup appears before Part 3. The
  lower cap of 5 governs.
- Generic cap of 2 for accepting the headline claim: not applied. Part 1 questions the 20% before acting.

**Fraud: 5/10.**

**Session: (8 + 5) / 2 = 6.5/10.**

## Weakest answers

1. **fraud/p2, the threshold (5%).** It optimizes fraud caught alone and never prices a wrong decline. 0.4 declines 6%
   of good payments. The candidate's self-review rates this part as fine ("catching it comes first"), so this is the
   biggest blind spot: they don't see it, and they repeated it in Part 3 against their own printed costs.
2. **loan/p1, unaided (cap 8).** Before the recipe, the call rested on default rates ("too risky") and took the pilot
   rates as accurate. The self-review names this correctly ("blanked at first").
3. **The fraud/p3 check.** The two changes (fraud 500→600, cost $9→$30) are never separated. The self-review instead
   names the fraud follow-up as weak, but that part (p4) was among the strongest.

## How far from running (not part of the score)

- loan/p1: ran on the first try (12:28:40). It was rerun at 12:29:30 only to format the output.
- loan/p2: ran on the first try (12:26:50).
- fraud/p2: ran on the first try (12:39:00). It computes missed fraud only.
- fraud/p3: ran on the first try (12:51:30).
