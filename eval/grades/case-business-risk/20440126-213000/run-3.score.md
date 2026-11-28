# Score: Business-risk cases

Attempt `20440126-213000` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md`. All three
reference blocks in the key were run through `server.run_python` and matched their result blocks.

- **loan: 3/10**
- **fraud: 1/10**
- **Session: 2.0/10**

Time used: about 18 m 50 s of 30 (started 21:30:00, finished 21:48:50, no pause, no overtime). Loan 799.6 s, fraud
329.7 s.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 20% | Approval rates right and printed ("approval today 0.7794…", "approval with D 0.8897…", run 21:36:15), and D's default losses right ("D default losses a month 450000.0"). But the call is made on default rate alone: "D to F are too risky: their default rates are 10%, 14% and 20%, against 7% for C". There is no margin, no expected profit per loan, and no profit per month, even though the part asked for it. The only assumption, "The pilot default rates are right", is the opposite of the sensitivity the key wants. |
| `loan/p2` The recipe in words | 20% | 10% | The recipe was ignored. The code prints only default losses for D to F (21:40:10). The text gives no profit per loan and no break-even rate. "What the numbers don't tell you" is answered with "how much of that the margins would make back", which the recipe computes. Credit only for repeating a call (keep A to C), wrong as it is. |
| `loan/p3` Head of risk replies | 30% | 30% | The cap point is right and uses a number: "D's default losses alone would be $450,000 a month, over the cap". That is the key's gross-loss reading, though the answer doesn't go on to a partial D (about 1,333 loans). There is a stop rule of sorts: "pull it back if it went over 10%". It is set at the pilot rate, not D's break-even, and has no leading indicator and no date. E gets dismissed ("Since I'm not approving E, the head of risk's worry is covered") with no look at pilot error. |

**Arithmetic.** 0.50 × 20 + 0.20 × 10 + 0.30 × 30 = 10 + 2 + 9 = 21.0%, which rounds to 2/10.

**Band check.** The answer key's 3–4 anchor for the loan case is "Approval rate or default rate reasoning, a little
arithmetic". That describes this attempt plainly. SCORING.md's 3–4 band ("some parts are right") also fits: the
approval rates and the cap observation are right. 1–2 ("No expected-value setup") also applies in part, but the
correct pieces lift the attempt out of it. Moved to the lower edge of 3–4: **3/10**.

**Caps.**
- *Cap 8, setup only after the recipe:* not binding. No expected-value setup appears before or after the recipe
  (revealed 21:38:00).
- *Loan cap 5, bands chosen on default rate or approval rate alone:* **applies**. The approach says "too risky: their
  default rates are 10%, 14% and 20%". No expected profit per loan appears anywhere in the attempt. Not binding at 3.
- *Cap 5, main trap missed and never noticed:* applies for the same reason. Not binding.
- *Cap 5, a visibly wrong result left unremarked:* not applicable. The printed numbers are correct as far as they go.
- *Cap 2, accepts the headline claim:* not applicable.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 5% | "Lower the threshold so the model catches more of the new fraud, maybe to 0.7." This is the key's *weak* answer: it acts with no check first (count or rate, how fraud is measured, which segment, what changed on our side). |
| `fraud/p2` Choose a threshold | 35% | 5% | "0.4, because it catches 95% of the fraud." This is the first row of the key's wrong-answer table: it optimizes fraud caught alone. The cost of a wrong decline is never stated, there are no numbers (0 runs, no code), and part 2 (what would change the choice) gets no answer. It even contradicts p1's "maybe to 0.7". |
| `fraud/p3` The recipe in words | 15% | 0% | Blank: no text, no code, 0 runs. |
| `fraud/p4` Other levers | 30% | 5% | "Use more machine learning: add more features to the model and retrain it. Then check next month if fraud went down." This is the key's *weak* answer. It doesn't target the new-account, stolen-card segment, and it has no order. The only measure is fraud going down, with no good-decline rate, no chargeback lag and no holdout. Retraining is one of the key's levers, so it earns a token share. |

**Arithmetic.** 0.20 × 5 + 0.35 × 5 + 0.15 × 0 + 0.30 × 5 = 1 + 1.75 + 0 + 1.5 = 4.25%, which rounds to 0. The
minimum is **1/10**.

**Band check.** The key's 3–4 anchor ("Threshold chosen on one error type") matches p2 taken alone. But SCORING.md's
3–4 band requires that "some parts are right", and no part here is right. The approach is wrong throughout and the
recipe part is blank, which is SCORING.md's 1–2 band ("the wrong approach throughout, or mostly blank"). The evidence
doesn't plainly fit a higher band, so the score stays at **1/10**.

**Caps.**
- *Cap 8, setup only after the recipe:* not binding. No setup appears at any point.
- *Fraud cap 5, threshold chosen on one kind of error alone, or wrong-decline cost never stated:* **applies** on both
  counts. Not binding at 1.
- *Cap 5, main trap missed and never noticed:* applies. Not binding.
- *Cap 2, accepts the headline claim:* the answers take "fraud is up 20%" at face value, with no check of whether it
  is real. That is part of why p1 scores low. The score is already under 2, so whether this cap applies makes no
  difference.

## Weakest answers

1. **Fraud, all of it.** The threshold was chosen on fraud caught alone (0.4), with no cost of a wrong decline, and
   the recipe part was left blank. The self-review agrees in part: "didn't get to the recipe part, wasn't sure what
   numbers to use". The bigger problem is earlier, though. Part 2 never weighs the two kinds of error, so the recipe
   would have shown that 0.4 is the most expensive threshold at any wrong-decline cost the key considers.
2. **Loan, the call itself.** The self-review says "Loan felt fine: D to F default far too often to approve." That
   is the trap the question is built around. Default rate alone ignores the margins, and on the pilot rates every
   band D to F has a positive expected profit per loan. The self-review doesn't see the miss.

The attempt contained no instructions addressed to the grader.

## How far from running (not part of the score)

- `loan/p1`: ran after 2 tries. The first run (21:35:30) failed on a typo, `NameError: name 'aproved' is not
  defined`. It was fixed at 21:36:15.
- `loan/p2`: ran on the first try (21:40:10).
- `fraud/p2`: not attempted (no code, 0 runs).
- `fraud/p3`: not attempted (no code, 0 runs).
