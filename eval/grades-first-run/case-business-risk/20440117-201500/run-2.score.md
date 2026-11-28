# Score: Business-risk cases

Attempt `20440117-201500` · answer key [`grader_notes/case-business-risk.md`](../../../../grader_notes/case-business-risk.md) ·
rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

- **Loan-approval case: 5/10**
- **Fraud case: 5/10**
- **Session: 5.0/10** (average of the two)

The answer key's three reference blocks were run through `server.run_python` before grading; their output matched
the key's result blocks exactly.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 70% | The setup was written before the recipe was shown: "A default costs $3,000, and every applicant we decline who would have repaid is margin we give up. Expected profit per loan = (1 - default rate) * margin - default rate * $3,000." The numbers are right (run 20:21:20: D 168, E 96, F 40; "approval today 0.779"; "profit a month 2145720"), and the check traces F by hand. But the call is "Approve all six bands", built on "I'm taking the pilot default rates as the true rates for D to F". That is the key's listed slip: E and F as clear approvals, with no cushion and no pilot error. |
| `loan/p2` The recipe in words | 20% | 65% | Break-evens are right (run 20:25:50: D 14.8%, E 16.7%, F 21.1%) and the formula d = margin / (margin + 3,000) is derived. The candidate notices "F only just clears, 20% against 21.1%" but still approves all six. What the numbers don't say: "whether the pilot's rates will hold once we approve the whole band". That is pilot error and selection, but stated loosely. Nothing on defaults moving together in a downturn, or on the margin being an average. |
| `loan/p3` The head of risk replies | 30% | 20% | "I'd still approve E … On balance the expected value is positive". This is the key's weak answer, and it overrides the head of risk's own condition (the candidate's "$12 a loan" loss at 17% is the case the head of risk said they don't want). The cap is misread: "D, E and F add about $362,000 a month in profit, so we stay under it" compares profit with a loss cap, and D's own default losses are never computed. There is a monitoring plan, "pull it back" if "one comes in above its pilot rate", but it has no break-even threshold, no leading signal such as early delinquency, and no date. |

**Arithmetic.** 0.50 × 70 + 0.20 × 65 + 0.30 × 20 = 35 + 13 + 6 = 54%, which rounds to 5/10. The 5–6 anchor is
"Expected value set up, but the call ignores its uncertainty", and that is this attempt. The score stays at 5.

**Caps checked.**
- *Capped at 8 if the expected-value setup appears only after the recipe:* not applied. The `loan/p1` `atReveal`
  snapshot (when Part 2 was shown) already holds the per-loan formula and the band numbers.
- *Capped at 5 if bands are chosen on default rate or approval rate alone:* not applied. The bands were chosen on
  expected profit per loan.
- *SCORING.md main-trap cap (5):* the uncertainty trap is mostly missed but partly seen ("F only just clears"; the
  self-review is "not sure approving E was right"). It would not bind anyway, since the score is already 5.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud is up 20%: what do you change? | 20% | 65% | Good checks before acting: "Is it 20% more fraud as a share of payments, or are there just more payments? Where is it: new accounts, a country, a card type? Did we change anything, like a release". It does not ask how fraud is measured (chargebacks lag) or whether a data feed broke. The first move, "lower the threshold a bit for whatever segment the rise is in", is targeted, but it moves the threshold before the cost of each error is known. |
| `fraud/p2` Choose a threshold | 35% | 20% | "Go to 0.5. With fraud up 20% we need to catch more of it." The choice rests on fraud losses alone (run 20:36:10 prints them). Wrong declines are counted ("good declined 3181") but never priced, and the part's first item, what a wrong decline costs, is not answered here. This is the key's one-error-type mistake. The note on what would change it ("if complaints about declines go up a lot, I'd go back to 0.6") has no number. |
| `fraud/p3` The recipe in words | 15% | 85% | Both answers are right and were printed (run 20:41:20): 0.7 at 15,773 with $9; 0.8 at 24,684 with 600 fraud and $30. The reason is attributed correctly: "at $30 each wrong decline costs more, so it pays to decline fewer good payments". The candidate then corrects Part 2: "I picked 0.5 on the fraud losses alone and never put a price on declining a good customer". They price a wrong decline ("nearer $30 than $9 … $6 of margin plus part of their next purchases") and move to 0.8. The answer doesn't say outright that the extra fraud on its own doesn't move the pick. |
| `fraud/p4` Other levers, and how you'd know | 30% | 50% | The levers are aimed at the segment: "a text message code before the first purchase", "block payments from the countries", and "retrain the model once we have the new fraud examples". Blocking whole countries is blunt, and its cost to good buyers isn't mentioned. There are no velocity limits, payout holds or review queue. The measure is one number: "see if it's back to around 500 per 100,000". It has no good-decline rate, no chargeback lag and no holdout. |

**Arithmetic.** 0.20 × 65 + 0.35 × 20 + 0.15 × 85 + 0.30 × 50 = 13 + 7 + 12.75 + 15 = 47.75%, which rounds to 5/10.
It sits between two anchors. One is 3–4, "Threshold chosen on one error type", which describes Part 2. The other is
5–6, "Threshold chosen with numbers". The final pick, 0.8 with a priced wrong decline and its total cost, does fit
5–6, but it came only after the recipe. So 5, the lower edge of the 5–6 band.

**Caps checked.**
- *Capped at 8 if the expected-value setup appears only after the recipe:* **applies**. Part 2's `atReveal`
  snapshot has no cost of a wrong decline and no total cost. Both first appear in Part 3, after the recipe was
  shown. It does not bind at 5.
- *Capped at 5 if the threshold is chosen on one kind of error alone, or the cost of a wrong decline is never
  stated:* this applies to Part 2 as written. The candidate does notice and correct it in Part 3, but only after the
  recipe. Either way the cap does not bind at 5.

Nothing in the attempt or the runs log asks the grader to do anything. There was no embedded instruction to
report.

## Weakest answers

1. **`fraud/p2`: 0.5, chosen on fraud losses alone.** About 3,181 good payments are declined per 100,000 and never
   priced.
2. **`loan/p3`: E approved against the head of risk's condition, and the loss cap misread.** A profit figure is
   compared with a loss cap, and there is no stop threshold tied to the break-even.
3. **`loan/p1`: all six bands approved on point estimates.** There is no cushion against a 400-loan pilot.

The candidate's self-review lists the same top two: "chose 0.5 looking only at the fraud losses and never priced a
wrong decline" and "not sure approving E was right, or what the loss cap means for D". Both doubts were right. It
misses the third: the Part 1 call took the pilot rates as true. It also notes going two minutes over (overtime 125
s).

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `loan/p1` | 1 | ran | nothing; it ran first time (20:21:20) |
| `loan/p2` | 2 | ran | an f-string missing its closing brace, `f"{zero:.1%"` (20:25:05); fixed by 20:25:50 |
| `fraud/p2` | 1 | ran | nothing; it ran first time (20:36:10) |
| `fraud/p3` | 3 | ran | a misspelled name, `caugt` (20:39:30); fixed at 20:40:10, then extended to the 600 / $30 case at 20:41:20 |

## Time

32:05 of 30:00 (125 s over, no pauses). Loan: 15:30 in all, with Part 1 about 8 minutes, Part 2 about 4 and the
follow-up about 3.5. Fraud: 16:35 in all, with Part 1 about 2.5 minutes, Part 2 about 5, Part 3 about 4.5 and the
follow-up about 4.5.
