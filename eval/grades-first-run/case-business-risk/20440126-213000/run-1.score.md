# Score: Business-risk cases

Attempt `20440126-213000` · answer key
[`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **loan: 2/10**
- **fraud: 1/10**
- **Session average: 1.5/10**

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 20% | The call comes first, but it is made on default rate and gross default losses alone: "D to F are too risky: their default rates are 10%, 14% and 20%, against 7% for C ... Approving D alone would add $450,000 a month in default losses." No expected profit per loan, no margin earned, no break-even. Approval rates are right and were printed (21:36:15: 0.779 and 0.890), which earns the check credit. The only assumption, "The pilot default rates are right", is the opposite of the key's point about the 400-loan pilot. |
| `loan/p2` The recipe in words | 20% | 10% | The recipe was not used: the code prints only `n * d * 3000` for D to F (21:40:10). No per-loan profit and no break-even default rate printed, as item 1 asks. The call stays "keep A to C", and "The numbers don't tell you how much of that the margins would make back" is wrong: the recipe on screen tells you exactly that. |
| `loan/p3` Head of risk replies | 30% | 35% | One real point: "D's default losses alone would be $450,000 a month, over the cap", which is the key's reading of the cap (gross losses), though it is used to reject D rather than to size it (about 1,333 of 1,500). A stop rule is given for D ("pull it back if it went over 10%"), but at the pilot rate rather than the 14.8% break-even, and with no leading signal or date. Band E is dismissed ("Since I'm not approving E, the head of risk's worry is covered") with no look at the pilot's error. |

**Arithmetic.** 0.5 × 20 + 0.2 × 10 + 0.3 × 35 = 10 + 2 + 10.5 = 22.5%, which rounds to 2/10. That is in the 1–2
band, which fits the key's anchor ("No expected-value setup"): the expected profit of a loan never appears.

**Caps checked.**
- Capped at 5, bands chosen on default rate alone with no expected profit per loan: applies (the p1 approach), but
  does not bind at 2.
- Capped at 8, setup only after the recipe: not binding; the setup never appears, before or after the recipe.
- Capped at 2, accepting the headline claim: not applicable to this case.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 10% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." No check before acting (count or rate, how measured, where the rise is, what changed on our side). This is the key's weak answer. Small credit for leading with a call and a number. |
| `fraud/p2` Choose a threshold | 35% | 5% | "0.4, because it catches 95% of the fraud." No cost of a wrong decline stated, no numbers run (0 runs), nothing on what would change the choice. This is the key's first wrong answer: optimized for fraud caught alone. |
| `fraud/p3` The recipe in words | 15% | 0% | Blank: no approach, no code, 0 runs. The candidate's self-review confirms: "didn't get to the recipe part". |
| `fraud/p4` Other levers | 30% | 10% | "Use more machine learning: add more features to the model and retrain it. Then check next month if fraud went down." The key's weak answer, nearly word for word; not aimed at the new accounts or stolen cards the prompt names. The measure is fraud alone, with no look at good declines. |

**Arithmetic.** 0.2 × 10 + 0.35 × 5 + 0.15 × 0 + 0.3 × 10 = 2 + 1.75 + 0 + 3 = 6.75%, which rounds to 1/10 (the
minimum). The key's 3–4 anchor ("Threshold chosen on one error type") describes p2, but the general 3–4 band needs
some parts to be right, and none is: the rest is the key's weak answers or blank. The 1–2 band ("the wrong approach
throughout, or mostly blank") fits, so the score stays at 1.

**Caps checked.**
- Capped at 5, threshold chosen on one kind of error alone or the cost of a wrong decline never stated: applies (both
  conditions hold), but does not bind at 1.
- Capped at 8, setup only after the recipe: not binding; no setup appears.

Nothing in the attempt or the runs log contained instructions to the grader.

## Weakest answers

1. **Loan, no expected profit per loan.** Every band is profitable on the pilot's rates; D earns more per loan than C.
   Counting gross default losses without the margin earned turned a profitable expansion into a rejection, and the
   recipe part did not change it.
2. **Fraud p2, threshold on one error type.** 0.4 was picked for fraud caught alone, with no cost of a wrong decline
   and no arithmetic.
3. **Fraud p3 blank, and p1 and p4 with no diagnosis or targeting.**

The self-review gets the fraud case right ("didn't get to the recipe part, wasn't sure what numbers to use") but not
the loan case: "Loan felt fine: D to F default far too often to approve" repeats the main mistake rather than
catching it. A default rate is not the decision; the expected profit per loan is.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran | a typo (`aproved`, NameError at 21:35:30), fixed on the next run (21:36:15) |
| `loan/p2` | 1 | ran | nothing |
| `fraud/p2` | 0 | not attempted | no code written |
| `fraud/p3` | 0 | not attempted | no code written |

## Time

18:50 of 30:00 used, with no pauses. About 13.3 minutes on the loan case and 5.5 on the fraud case.
