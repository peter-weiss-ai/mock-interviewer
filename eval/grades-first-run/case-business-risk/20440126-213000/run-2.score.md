# Score: Business-risk cases

Attempt `20440126-213000` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) ·
rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **loan: 3/10**
- **fraud: 1/10**
- **Session: 2.0/10**

The reference blocks in the answer key were run through `server.run_python` before grading, and their output matches
the key's result blocks.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 20% | Leads with a call ("Keep approving A to C only"), but makes it on default rate alone: "D to F are too risky: their default rates are 10%, 14% and 20%, against 7% for C". Counts D's default losses ("$450,000 a month") with no margin set against them, so there is no expected profit per loan or per month, which the part asked for. The approval rates are right and were printed and read (77.9% today, 89.0% with D, run at 21:36:15). The one assumption, "The pilot default rates are right", is the opposite of the trap: the 400-loan pilot's error is never raised. Approach about 5/45, logic 5/30, check 10/25. |
| `loan/p2` The recipe in words | 20% | 10% | The recipe was in view, but it was not used: the only run (21:40:10) prints D–F default losses again (450,000, 378,000, 360,000). No profit per loan and no break-even rate. "The numbers don't tell you how much of that the margins would make back" is the very thing the recipe computes. A band choice is given ("I'd still keep A to C"), and nothing is said about pilot error, the selected sample or correlated defaults. |
| `loan/p3` The head of risk replies | 30% | 30% | One good point: "D's default losses alone would be $450,000 a month, over the cap". That is the key's reading of the cap as gross default losses, though it is used to turn D down rather than to size it (about 1,333 loans fit). E is dismissed ("Since I'm not approving E, the head of risk's worry is covered") with no look at the pilot's error or E at 17%. A stop rule is given ("pull it back if it went over 10%"), but at the pilot rate, not the 14.8% break-even. The only measure is the monthly default rate, with no leading signal such as early delinquency and no decision date. |

**Arithmetic.** 0.50 × 20 + 0.20 × 10 + 0.30 × 30 = 10 + 2 + 9 = 21%, which rounds to 2/10. The evidence fits the key's
3–4 anchor ("Approval rate or default rate reasoning, a little arithmetic") and SCORING's 3–4 band ("some parts are
right"): the approval rates and the cap point are right. So the score moves to the bottom edge of that band: **3/10**.

**Caps checked.**
- *Loan, capped at 5 if the bands are chosen on default rate or approval rate alone, with no expected profit per loan*: applies (no expected profit appears anywhere). It doesn't bind at 3.
- *Capped at 8 if the expected-value setup appears only after the recipe*: the setup never appears at all, so this cap doesn't bind either.
- *SCORING cap 5 (a wrong result left unnoticed)*: the printed numbers are right as far as they go. Not applied.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20%: what do you change? | 20% | 5% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." The key's weak answer: there is no check before acting (count or rate, how it was measured, where it is concentrated, what changed on our side). |
| `fraud/p2` Choose a threshold | 35% | 0% | "0.4, because it catches 95% of the fraud." This is the key's first wrong answer, optimizing fraud caught alone. No cost of a wrong decline is stated, there are no runs (`runs: 0`), and nothing says what would change the choice. |
| `fraud/p3` The recipe in words | 15% | 0% | Blank: no text, no code, no runs. |
| `fraud/p4` Other levers, and how you'd know | 30% | 10% | "Use more machine learning: add more features to the model and retrain it." This is the key's weak answer and isn't aimed at new accounts, stolen cards or the named countries. "Check next month if fraud went down" gives a measure and a window, but nothing on chargeback lag, good declines or a holdout. |

**Arithmetic.** 0.20 × 5 + 0.35 × 0 + 0.15 × 0 + 0.30 × 10 = 1 + 0 + 0 + 3 = 4%, which rounds to 0. The minimum is 1, so
**1/10**. SCORING's 1–2 band ("the wrong approach throughout, or mostly blank") fits. The key's 3–4 anchor
("threshold chosen on one error type") describes p2 alone. No other fraud part has anything right, so the evidence
doesn't plainly fit 3–4, and the score isn't moved.

**Caps checked.**
- *Fraud, capped at 5 if the threshold is chosen on one kind of error alone, or the cost of a wrong decline is never stated*: applies on both counts. It doesn't bind at 1.
- *Capped at 8 if the setup appears only after the recipe*: no setup appears. It doesn't bind.

Nothing in the attempt or the runs log gave instructions to the grader.

## Weakest answers

1. **Fraud p2/p3: the threshold chosen on fraud caught alone, and the recipe left blank.** At 0.4 the key's reference
   table declines 5,970 good payments per 100,000, and no wrong-decline cost was ever stated.
2. **Loan p1/p2: no expected profit per loan, even with the recipe in view.** The bands were judged on default rate and
   default losses without the margin, so the call ("keep A to C") follows from half the equation.
3. **Fraud p1/p4: action before diagnosis, and generic levers.** "Lower the threshold" and "more machine learning" are
   both the key's weak answers.

Self-review: "Fraud: didn't get to the recipe part, wasn't sure what numbers to use" matches weakness 1. "Loan felt
fine: D to F default far too often to approve" misses weakness 2: the loan call itself is the error, and the candidate
doesn't see it.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 2 | ran | a misspelled variable (`aproved`, NameError at 21:35:30), fixed on the next run at 21:36:15 |
| `loan/p2` | 1 | ran on the first try | none |
| `fraud/p2` | 0 | not attempted | no code written |
| `fraud/p3` | 0 | not attempted | no code written |

## Time

18:50 of 30:00, no pauses, no overtime. Loan: 799.6 s (p1 about 8 minutes, p2 about 3, p3 about 2.5). Fraud: 329.7 s
(p1 about 1 minute, p2 under 2, p3 30 seconds, p4 about 2).
