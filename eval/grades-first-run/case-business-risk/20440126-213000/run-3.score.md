# Score: Business-risk cases

Attempt `20440126-213000` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) ·
rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**loan: 3/10**
**fraud: 1/10**
**Session: 2.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 20% | Leads with a call ("Keep approving A to C only"), but the reason is default rate alone: "D to F are too risky: their default rates are 10%, 14% and 20%, against 7% for C". The only cost counted is the loss side ("Approving D alone would add $450,000 a month in default losses"). The margin earned on repaid loans is never set against it, so there is no expected profit per loan and no profit per month, which the part asks for. The approval rates are right and printed (0.779 today, 0.890 with D, run at 21:36:15). The assumption "The pilot default rates are right" takes the 400-loan pilot at face value. |
| `loan/p2` The recipe in words | 20% | 10% | The recipe gives the per-loan formula, but the code only repeats gross default losses (D 450,000, E 378,000, F 360,000, run at 21:40:10). No profit per loan, no break-even rate. The call stays "I'd still keep A to C". The one sentence on what the numbers don't say ("how much of that the margins would make back") names the very thing the recipe computes, so it isn't a limit of the data. |
| `loan/p3` The head of risk replies | 30% | 30% | One right point: "D's default losses alone would be $450,000 a month, over the cap", which matches the key's reading of the cap as gross losses. E is set aside only because it wasn't approved ("the head of risk's worry is covered"), with no look at the pilot's error or E's break-even. There is a stop rule for D ("pull it back if it went over 10%"), but 10% is the pilot rate, not D's break-even (14.8%), and no leading measure or date is given. |

**Arithmetic.** 0.50 × 20 + 0.20 × 10 + 0.30 × 30 = 10 + 2 + 9 = 21%, which rounds to 2/10. The evidence fits the
key's 3–4 anchor exactly ("Approval rate or default rate reasoning, a little arithmetic"): the approval rates and loss
totals are right, and the cap point in the follow-up is right. SCORING's 3–4 band ("some parts are right, but it
misses the main traps") fits better than 1–2, so the score moves to the nearest edge of that band: **3/10**.

**Caps checked.**
- *Capped at 8, setup only after the recipe:* not binding. The expected-value setup never appears, before or after
  the recipe (shown at 21:38:00).
- *Loan, capped at 5, bands chosen on default rate alone with no expected profit per loan:* applies. It doesn't bind
  because the score is already below 5.
- *SCORING's main-trap cap at 5:* applies for the same reason (the margin is never counted). It doesn't bind either.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20%: what do you change? | 20% | 10% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." This is the key's weak answer: nothing is checked first (count or rate, how fraud is measured, where the rise is concentrated, whether anything changed on our side). Some credit for committing to a specific move. |
| `fraud/p2` Choose a threshold | 35% | 5% | "0.4, because it catches 95% of the fraud." This is the key's first wrong answer: it optimizes for fraud caught alone and ignores the 5,970 good payments declined per 100,000. The cost of a wrong decline is never stated, nothing says what would change the choice, and no code was written (0 runs). |
| `fraud/p3` The recipe in words | 15% | 0% | Left blank: no approach, no code, 0 runs. |
| `fraud/p4` Other levers, and how you'd know | 30% | 10% | "Use more machine learning: add more features to the model and retrain it." This is the key's weak answer, and it isn't aimed at the new-account, stolen-card segment the prompt names. "Check next month if fraud went down" is a measure, but a bare one: no good-decline rate, no chargeback lag, no holdout. |

**Arithmetic.** 0.20 × 10 + 0.35 × 5 + 0.15 × 0 + 0.30 × 10 = 2 + 1.75 + 0 + 3 = 6.75%, which rounds to 1/10 (the
minimum is 1). That sits in the 1–2 band ("wrong approach throughout, or mostly blank"). Every part is the key's weak
or wrong answer, and one part is blank. The key's 3–4 anchor ("threshold chosen on one error type") also describes
part 2, but nothing in the question is right, which SCORING's 3–4 band needs ("some parts are right"). So the score
stays at **1/10**.

**Caps checked.**
- *Capped at 8, setup only after the recipe:* not binding. No cost setup appears at any point.
- *Fraud, capped at 5, threshold chosen on one kind of error alone or the wrong-decline cost never stated:* applies on
  both counts. It doesn't bind because the score is below 5.

**Session.** (3 + 1) / 2 = **2.0/10**.

**Material in the attempt addressed to the grader:** none found.

## Weakest answers

1. **Fraud part 2, the threshold.** 0.4 was chosen on fraud caught alone, and the cost of a wrong decline was never
   named, so the two errors were never weighed.
2. **Loan parts 1 and 2, no expected profit.** Only default losses were counted. The margin on the roughly 90% of
   loans that repay was left out, even after the recipe spelled out the formula.
3. **Fraud part 3, blank,** and **fraud parts 1 and 4,** with no diagnosis before acting and no levers aimed at the
   segment.

The candidate's self-review gets the fraud case partly right ("didn't get to the recipe part, wasn't sure what
numbers to use"), but it misses the bigger problem: the threshold was chosen without weighing costs. It rates the loan
case as fine ("D to F default far too often to approve"). That is the main trap of the loan case, not a strength:
default rate was used in place of expected profit.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran | a misspelled variable in the first run (`aproved`, 21:35:30), fixed in one try (21:36:15) |
| `loan/p2` | 1 | ran on the first try (21:40:10) | nothing |
| `fraud/p2` | 0 | not attempted | no code written |
| `fraud/p3` | 0 | not attempted | no code written |

## Time

18:50 of 30:00, no pauses, no overtime. Loan: about 13:20 (part 1 for 8 minutes, part 2 for 3, the follow-up for
about 2:20). Fraud: about 5:30 (part 1 for 1:10, part 2 for 1:40, part 3 for 30 seconds, the follow-up for about 2
minutes). About 11 minutes were left unused.
