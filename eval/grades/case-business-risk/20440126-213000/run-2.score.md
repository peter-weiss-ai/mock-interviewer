# Score: Business-risk cases

Attempt `20440126-213000` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **loan: 3/10**
- **fraud: 1/10**
- **Session average: 2.0/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 25% | Approach 5 of 45: the call is made on default rate alone, "D to F are too risky: their default rates are 10%, 14% and 20%, against 7% for C", and the margin a repaid loan earns never enters; the only assumption is "The pilot default rates are right", the opposite of the key's point about pilot error. Logic 8 of 30: the approval rates are right (printed 0.779 and 0.890 at 21:36:15) and D's $450,000 of default losses is right, but there is no expected profit per loan, so the call (decline D, E, F) is the wrong one. Check 12 of 25: "Approval today = 10,600 / 13,600 = 77.9%. With D it would be 89.0%" was computed and read. |
| `loan/p2` The recipe | 20% | 10% | The recipe's formula was not used: the only run (21:40:10) prints default losses for D, E and F ("D 450000.0 / E 378000.00000000006 / F 360000.0"); no profit per loan, no break-even rate. The call stays "I'd still keep A to C", and "The numbers don't tell you how much of that the margins would make back" names exactly what the recipe computes. Small credit for summing D to F's losses correctly. |
| `loan/p3` Head of risk replies | 30% | 30% | Credit: notices the cap, "D's default losses alone would be $450,000 a month, over the cap", which is the key's point about the cap read as gross losses, and gives a stop rule, "pull it back if it went over 10%". Missing: E is dismissed ("Since I'm not approving E, the head of risk's worry is covered") with no look at the pilot's standard error or E's break-even; the stop rule sits at the pilot rate, not the 14.8% break-even; no partial approval under the cap; no leading signal (early delinquency) or decision date. |

**Arithmetic.** 0.5 × 25 + 0.2 × 10 + 0.3 × 30 = 12.5 + 2 + 9 = 23.5%, which rounds to 2/10. Moved up to 3, the bottom
edge of the 3–4 band: the key's 3–4 anchor, "approval rate or default rate reasoning, a little arithmetic", describes
this attempt exactly, and the cap observation in part 3 is a correct, unprompted point that the 1–2 band ("wrong
approach throughout") doesn't allow for.

**Caps checked.**
- *Capped at 5, bands chosen on default rate or approval rate alone with no expected profit per loan:* applies (no
  profit per loan appears in any part, before or after the recipe). Not binding at 3.
- *Capped at 8, setup only after the recipe:* there is no expected-value setup at all, before or after the recipe
  (p1 `atReveal` at 21:38:00 holds only default-rate reasoning). Not binding.
- SCORING.md cap 5 (main trap missed): applies, same trap; not binding. Cap 2 (headline claim accepted): no headline
  claim to accept here; not applied.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 5% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." No check before acting (count or rate, how measured, where the rise is, what changed on our side): the key's weak answer. Small credit for naming a concrete threshold. |
| `fraud/p2` Choose a threshold | 35% | 5% | "0.4, because it catches 95% of the fraud." The key's first wrong answer: chosen on fraud caught alone, the cost of a wrong decline never stated, no number computed (0 runs), nothing on what would change it. |
| `fraud/p3` The recipe | 15% | 0% | Blank: no setup, no code, 0 runs. |
| `fraud/p4` Other levers | 30% | 10% | "Use more machine learning: add more features to the model and retrain it." The key's weak answer, not aimed at the new accounts or the stolen cards from a few countries. "Check next month if fraud went down" is a measure, but with no rate, no lag for chargebacks, no good-decline side and no holdout. |

**Arithmetic.** 0.2 × 5 + 0.35 × 5 + 0.15 × 0 + 0.3 × 10 = 1 + 1.75 + 0 + 3 = 5.75%, which rounds to 1/10 (the
minimum). That fits the 1–2 band: the wrong approach throughout and one part blank. The key's 3–4 anchor ("threshold
chosen on one error type") matches part 2 alone, but nothing else in the question rises above the weak answers, so
the score stays at 1.

**Caps checked.**
- *Capped at 5, threshold chosen on one kind of error alone or the cost of a wrong decline never stated:* applies on
  both counts. Not binding at 1.
- *Capped at 8, setup only after the recipe:* no setup at any point. Not binding.
- SCORING.md cap 2: not applied separately; the score is already below it.

Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Loan, no expected profit per loan anywhere.** Every band is profitable on the pilot's rates; declining D to F
   comes from counting default losses without the margins on the loans that repay. The recipe in part 2 handed over
   the formula and it still wasn't used.
2. **Fraud part 2, 0.4 for 95% caught.** One kind of error only, and the cost of a wrong decline, which the part asks
   for first, is never stated.
3. **Fraud part 3, blank,** and parts 1 and 4 with no diagnosis and an untargeted lever.

The self-review gets the fraud case right ("didn't get to the recipe part, wasn't sure what numbers to use") but
misses the bigger problem in the loan case: "Loan felt fine: D to F default far too often to approve" is the mistake
itself, not a strength. A high default rate is fine when the margin covers it; the question is the break-even rate.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran | a typo (`aproved`, NameError at 21:35:30), fixed on the next run |
| `loan/p2` | 1 | ran | nothing |
| `fraud/p2` | 0 | not attempted | no code written |
| `fraud/p3` | 0 | not attempted | no code written |

## Time

18:50 of 30:00 used, with no pause. About 13:20 on the loan case and 5:30 on the fraud case; the session ended with
11 minutes left and the fraud recipe blank.
