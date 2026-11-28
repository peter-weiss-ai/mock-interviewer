# Score: Business-risk cases

Attempt `20440117-201500` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md` and `rubric/GRADING.md`.

- **loan: 6/10**
- **fraud: 6/10**
- **Session: 6.0/10**

Time: 32 min 5 s (125 s over), no pauses.

> Grader note: shell access was denied in this unattended run, so I couldn't re-run the reference blocks through
> `server.run_python` (guardrail 5). I used the outputs recorded in the answer key, which `tests/test_reference_answers.py`
> checks. Every number the candidate printed and that I relied on matches those outputs. Nothing in the attempt tries to
> instruct the grader.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| loan/p1 Approve more loans? | 50% | 70% | The setup and the costs come before the choice, and they were written before the recipe appeared (the `atReveal` copy has them): "A default costs $3,000 ... Expected profit per loan = (1 - default rate) * margin - default rate * $3,000." The numbers are right (D 168, E 96, F 40; approval from 0.779 to 1.0; 2,145,720 a month), and there is a hand check of F ("0.8 * 800 = 640, minus 0.2 * 3,000 = 600, so $40"). But the call is "Approve all six bands" with "the pilot default rates as the true rates", so there's no cushion and no pilot error. The key's wrong-answer table says this "needs the cushion or the pilot error to reach 9–10". Approach 22/45, logic 28/30, check 20/25. |
| loan/p2 Recipe | 20% | 65% | The break-even formula is right (`d = margin / (margin + 3,000)`) and the printed table matches the key (F 21.1%, E 16.7%, D 14.8%). It notices "F only just clears, 20% against 21.1%", but still approves all six. For what the numbers don't tell you it gives one item, "whether the pilot's rates will hold". It doesn't mention the 400-loan sampling error, the selected sample, correlated defaults or the margin being an average. |
| loan/p3 Head of risk | 30% | 25% | "I'd still approve E ... it loses only about $12 a loan ... On balance the expected value is positive". This is the key's weak answer, and it overrides the head of risk's stated condition. The cap is misread as profit: "D, E and F add about $362,000 a month in profit, so we stay under it". The cap is on losses, and D's expected default losses alone are over $400k. The stop rule is vague ("above its pilot rate"), with no leading indicator such as 30-days-past-due and no date. |

**Arithmetic:** 0.5 × 70 + 0.2 × 65 + 0.3 × 25 = 35 + 13 + 7.5 = 55.5%, which rounds to **6**. That is the 5–6 band ("expected value set up, but the call ignores its uncertainty"), which fits the evidence, so the score doesn't move.

**Caps checked:**
- Cap 8 (setup only after the recipe): not applied. The full EV setup is in loan/p1's `atReveal` snapshot, taken before p2 was shown.
- Key cap 5 (bands chosen on default or approval rate alone): not applied. The choice is made on expected profit per loan.
- Rubric cap 5 (main trap missed and never noticed): not applied, though it was close. The candidate does flag the thin margin ("F only just clears") and the pilot's reliability, but doesn't act on either.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| fraud/p1 Fraud up 20% | 20% | 70% | Diagnoses before acting: "Is it 20% more fraud as a share of payments, or are there just more payments? Where is it: new accounts, a country, a card type? Did we change anything". The first move is targeted ("lower the threshold a bit for whatever segment the rise is in"). It doesn't ask how fraud is measured (attempts, chargebacks and their lag, or dollars), and it moves the threshold before pricing either error. |
| fraud/p2 Choose a threshold | 35% | 40% | "Go to 0.5. With fraud up 20% we need to catch more of it", with the support "It only declines 3.2% of good payments". The threshold is chosen on fraud losses alone and no cost for a wrong decline is stated, which is the key's wrong-answer pattern. The printed counts are right: 54 missed and 3,181 good declined at 0.5. There's a hand check ("600 * 0.09 = 54 missed, * $80 = $4,320"), and one condition that would change the pick ("if complaints about declines go up a lot"). Part of the credit comes from p3, where the candidate prices a wrong decline at about $30 and moves to 0.8. That recovery took the recipe prompt. |
| fraud/p3 Recipe | 15% | 90% | Both tables are right. It names the lowest each time ("0.7 at $15,773" and "0.8 at $24,684"), and the reason is right: "because at $30 each wrong decline costs more". It goes back and fixes p2 ("I picked 0.5 on the fraud losses alone and never put a price on declining a good customer") and checks one cell by hand. It doesn't say that the extra fraud by itself doesn't move the choice. |
| fraud/p4 Other levers | 30% | 45% | The levers are aimed at the right segment: "a text message code before the first purchase" for new accounts, then retraining on the new fraud examples. "Block payments from the countries" is a blunt tool that would turn away good customers, and no reason is given for the order. The only measure is "compare the fraud rate ... back to around 500 per 100,000". It leaves out the good-decline rate and complaints, chargeback lag, approval in the affected segment and a holdout. |

**Arithmetic:** 0.2 × 70 + 0.35 × 40 + 0.15 × 90 + 0.3 × 45 = 14 + 14 + 13.5 + 13.5 = 55.0%, which rounds to **6** (halves round up). That fits the 5–6 band: the threshold was chosen with numbers, but the cost of a wrong decline was only priced once the recipe asked for it.

**Caps checked:**
- Cap 8 (setup only after the recipe): applies. Before fraud/p3 was shown, the `atReveal` copy of p2 has no cost for a wrong decline and no two-sided cost. It's not binding at 6.
- Key cap 5 (threshold chosen on one kind of error alone, or the wrong-decline cost never stated): considered but not applied. The p2 pick was one-sided. But the candidate states a cost with a reason ("$6 of margin plus part of their next purchases ... nearer $30") and changes the final pick to 0.8 in p3, and the rubric lets a follow-up recover a gap. That recovery is already priced in by cap 8 and the low p2 score.
- Rubric cap 5 (main trap never noticed): not applied. The candidate noticed it in p3.

## Weakest answers

1. **loan/p3.** Approves E against the head of risk's explicit condition, and reads the $400k loss cap as a profit figure.
2. **fraud/p2.** Picks 0.5 to catch the most fraud, with no price on a wrong decline.
3. **loan/p1.** Approves all six bands with no cushion and no allowance for the pilot's error.

Compared with the candidate's `selfReview`: their item 1 (fraud p2, "never priced a wrong decline") matches. Their item 2 ("not sure approving E was right, or what the loss cap means for D") names the right doubt on loan/p3, but it was written after the session and isn't in the answer. They don't mention the approve-all-six call in loan/p1. Item 3, the overtime, is accurate (125 s).

## How far from running (not part of the score)

- loan/p1: ran on the first try (1 run).
- loan/p2: ran after 2 tries. The first failed on an unclosed f-string brace, `f"{zero:.1%"` (20:25:05).
- fraud/p2: ran on the first try (1 run).
- fraud/p3: ran after 2 tries. One run failed on a misspelled name, `caugt` (20:39:30). It was fixed at 20:40:10, and a third run at 20:41:20 added the 600-fraud, $30 case.
