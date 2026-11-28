# Score: Business-risk cases

Attempt `20440117-201500` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **loan: 5/10**
- **fraud: 5/10**
- **Session: 5.0/10**

Every reference block in the answer key was run through `server.run_python` before grading, and its output matched
the key's result blocks. No question is marked `unscored`. Nothing in the attempt or the runs log asked the grader
to do anything.

Reveal times, from `startedAt` (20:15:00): loan/p2 (recipe) 20:23:10, loan/p3 20:27:00; fraud/p2 20:33:00,
fraud/p3 (recipe) 20:38:00, fraud/p4 20:42:30; finished 20:47:05.

## Loan approval

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 65% | Approach 25 of 45: the costs come first and the setup is right and unaided ("A default costs $3,000, and every applicant we decline who would have repaid is margin we give up. Expected profit per loan = (1 - default rate) * margin - default rate * $3,000"). But the call is "Approve all six bands", and the written assumption is the trap itself: "I'm taking the pilot default rates as the true rates for D to F". There's no look at the cushion and no mention of pilot error. Logic 25 of 30: the numbers printed at 20:21:20 are all right (D 168, E 96, F 40; approval 0.779 to 1.0; profit 2,145,720), but E and F are called clear approvals on +$96 and +$40. Check 15 of 25: "A to C are approved today, so they should come out positive", plus F worked by hand. Both checks were run and read. |
| `loan/p2` The recipe | 20% | 60% | The per-loan profits and the break-even rates are right (20:25:50: D 14.8%, E 16.7%, F 21.1%), and the break-even formula `d = margin / (margin + 3,000)` is derived. They see the thin cushion ("F only just clears, 20% against 21.1%, but it clears") but don't act on it: "I'd still approve all six". On what the numbers don't tell you, they partly reach pilot error and the selected sample ("whether the pilot's rates will hold once we approve the whole band"). Nothing on correlated defaults or the margin being an average. |
| `loan/p3` Head of risk replies | 30% | 25% | They choose "I'd still approve E" against the head of risk's stated condition, and "loses only about $12 a loan" (right) is weighed against the $96 instead of against how likely 17% is, with no standard error. The cap is misread: "D, E and F add about $362,000 a month in profit, so we stay under it". That compares profit with a cap on losses, and D's default losses alone are $450,000. There is a stop rule ("if one comes in above its pilot rate, I'd pull it back"), but it is set at the pilot rate, not break-even, with no leading indicator such as 30-day delinquency and no date. |

**Arithmetic.** 0.50 × 65 + 0.20 × 60 + 0.30 × 25 = 32.5 + 12 + 7.5 = 52.0%, which rounds to 5/10. That is in the
5–6 band, and the key's 5–6 anchor fits as written: "Expected value set up, but the call ignores its uncertainty".
It doesn't fit 7–8, because the call is wrong on E and F and both the cap and the pilot error are missed.

**Caps checked.**
- Cap 8 (setup only after the recipe): **not applied**. The formula and every band's profit were in loan/p1 at
  20:21:20, before the recipe appeared at 20:23:10.
- Cap 5 (bands chosen on default or approval rate alone): **not applied**. They chose on expected profit per loan.
- Cap 5 from SCORING.md (main trap missed and never noticed): **not applied**. The pilot's uncertainty is the trap,
  and loan/p2 half-notices it ("whether the pilot's rates will hold"). The score is 5 either way.

## Fraud

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20% | 20% | 65% | They diagnose before acting: "Is it 20% more fraud as a share of payments, or are there just more payments? Where is it: new accounts, a country, a card type? Did we change anything, like a release or a new payment method?" They don't ask how fraud is measured (chargebacks lag), and the first move is the threshold again ("lower the threshold a bit for whatever segment"), though aimed at the segment. |
| `fraud/p2` Choose a threshold | 35% | 20% | They choose "Go to 0.5" on fraud losses alone ("With fraud up 20% we need to catch more of it"), and the cost of a wrong decline is never stated, although item 1 asks for it first. The 20:36:10 run prints "good declined 3181" at 0.5, but that number is never priced ("It only declines 3.2% of good payments"). The assumption of 600 fraudulent and 99,400 good payments is written down, and the hand check of missed fraud is right. The only answer to what would change the choice is "if complaints about declines go up a lot, I'd go back to 0.6". This is the key's "0.4, 95% caught" wrong answer, one row over. |
| `fraud/p3` The recipe | 15% | 85% | Both runs are right and read: the lowest at $9 is 0.7 at $15,773, and at 600 fraud and $30 it is 0.8 at $24,684 (20:40:10, 20:41:20). The reason given is the right one ("because at $30 each wrong decline costs more"), though they don't say outright that the extra fraud alone wouldn't have moved it. They correct part 2 here: "I picked 0.5 on the fraud losses alone and never put a price on declining a good customer". They also price a wrong decline with a reason: "nearer $30 than $9 … $6 of margin plus part of their next purchases. So my pick is 0.8". |
| `fraud/p4` Other levers | 30% | 45% | The levers are aimed at the segment: "a text message code before the first purchase" for new accounts, then retraining "once we have the new fraud examples". But "block payments from the countries" is blunt, with no word on the good customers it would decline, and there are no velocity limits or review queue. The order is implied rather than argued. The only measure of success is the fraud rate ("back to around 500 per 100,000"): no good-decline rate, no chargeback lag, no holdout. |

**Arithmetic.** 0.20 × 65 + 0.35 × 20 + 0.15 × 85 + 0.30 × 45 = 13 + 7 + 12.75 + 13.5 = 46.25%, which rounds to
5/10. That puts it at the bottom edge of 5–6. Left unaided, the attempt fits the 3–4 anchor ("Threshold chosen on one
error type"). It stays at 5 because fraud/p3 prices the wrong decline with a reason and revises the pick to a
defensible 0.8. That came only with the recipe in view, and the cap below covers it.

**Caps checked.**
- Cap 8 (setup only after the recipe): **applies**. The cost-of-both-errors setup and the $30 wrong-decline cost
  appear only in fraud/p3, revealed at 20:38:00. It doesn't bind at 5.
- Cap 5 (threshold chosen on one kind of error alone, or the wrong-decline cost never stated): **met in fraud/p2 and
  recovered only after the recipe.** The choosing part picked 0.5 on fraud caught alone. The cost is stated, but
  only in fraud/p3. Whether or not this cap is applied, the score is 5.
- Cap 5 from SCORING.md (wrong result not noticed): **not applied**. They noticed and corrected it themselves.

## Weakest answers

1. **Fraud part 2, 0.5 on fraud losses alone.** They printed 3,181 good payments declined and never priced them.
   That is the key's main trap.
2. **Loan follow-up, E and the cap.** They approved E against the head of risk's own condition, with no standard
   error: 3 points is under two standard errors of a 400-loan pilot. They read the $400,000 loss cap against
   *profit*, which hides that D's default losses alone break it.
3. **Loan part 1, "approve all six" on point estimates.** They took the pilot rates as true, and F's cushion is
   1.1 points.

The candidate's own `selfReview` names the first two in the same order: "chose 0.5 looking only at the fraud losses
and never priced a wrong decline" and "not sure approving E was right, or what the loss cap means for D". It leaves
out the third: approving all six bands without weighing the pilot's error was the root of the loan follow-up
problem, not a separate slip. It also notes "Went two minutes over", which is accurate (`overtimeSec` 125).

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 1 | ran | nothing |
| `loan/p2` | 2 | ran | an unclosed f-string brace, `f"{zero:.1%"` (20:25:05), fixed in 45 seconds |
| `fraud/p2` | 1 | ran | nothing |
| `fraud/p3` | 3 | ran | a typo, `caugt` (20:39:30), fixed on the next run |

## Time

32:05 of 30:00 (125 seconds over). Loan took about 15.5 minutes and fraud about 16.5.
