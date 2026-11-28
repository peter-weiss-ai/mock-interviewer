# Score: Business-risk cases

Attempt `20440117-201500` · answer key `grader_notes/case-business-risk.md` · rubric `rubric/SCORING.md` and `rubric/GRADING.md`.

- **loan: 6/10**
- **fraud: 5/10**
- **Session: 5.5/10**

All three reference blocks in the answer key were run through `server.run_python` and matched their printed results.

## Loan-approval case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `loan/p1` Should we approve more loans? | 50% | 70% | Costs stated first and EV set up before the recipe: "A default costs $3,000, and every applicant we decline who would have repaid is margin we give up. Expected profit per loan = (1 - default rate) * margin - default rate * $3,000." Numbers right (D $168, E $96, F $40; 77.9% → 100%; run 20:21:20 printed `profit a month 2145720`). Check traced F by hand. But the call is "Approve all six bands" with "I'm taking the pilot default rates as the true rates", the key's listed gap: E and F approved with no cushion or pilot error. Approach 27/45, logic 22/30, check 20/25. |
| `loan/p2` The recipe | 20% | 70% | Break-evens right (run 20:25:50: `D 168.0 14.8%`, `E 96.0 16.7%`, `F 40.0 21.1%`). Notes "F only just clears, 20% against 21.1%" and "The numbers don't tell us whether the pilot's rates will hold once we approve the whole band". That's the selected-sample point, but it still approves all six. |
| `loan/p3` Head of risk replies | 30% | 25% | "I'd still approve E. Even if its default rate is 3 points higher, 17%, it loses only about $12 a loan ... the expected value is positive": this is the key's weak answer, since it approves a band that loses money in the stated scenario. The cap is misread: "D, E and F add about $362,000 a month in profit, so we stay under it". The cap is on losses, and the candidate never computed default losses. The stop rule is vague ("if one comes in above its pilot rate"): no threshold tied to break-even, no leading signal, no date. Credit goes to the per-loan arithmetic at 17% and to naming a per-band monthly measure. |

**Arithmetic.** 0.50 × 70 + 0.20 × 70 + 0.30 × 25 = 35 + 14 + 7.5 = 56.5%, which rounds to **6**. That sits in the 5–6 band and matches the key's 5–6 anchor ("Expected value set up, but the call ignores its uncertainty"). No move.

**Caps checked.**
- Recipe cap (8): not applied. The EV setup and numbers are in `loan/p1` `atReveal` (at 2336674990000), before the recipe was shown.
- Loan cap 5 (bands chosen on default or approval rate alone): not applied. Expected profit per loan is computed.
- General cap 5 (main trap missed and never noticed): not applied. The candidate partly notices pilot uncertainty in p2 ("whether the pilot's rates will hold"), though they don't act on it.
- Cap 2: not applicable.

## Fraud case

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `fraud/p1` Fraud up 20% | 20% | 65% | Diagnosis comes before action: "Is it 20% more fraud as a share of payments, or are there just more payments? Where is it: new accounts, a country, a card type? Did we change anything". The answer misses how fraud is measured (chargebacks lag). The first move is the threshold ("lower the threshold a bit for whatever segment"), chosen before the cost of each error is known. |
| `fraud/p2` Choose a threshold | 35% | 35% | Picks 0.5 on one error type: "With fraud up 20% we need to catch more of it ... fraud losses from $18,720 to $4,320. It only declines 3.2% of good payments." It never prices a wrong decline, which is the key's trap. The 600/99,400 assumption is written, and the 54-missed figure was traced by hand and matches the run at 20:36:10. A change condition is named ("if complaints about declines go up a lot"). The `atReveal` snapshot is unchanged. Partial credit comes from the follow-up recovery in p3 (it took the recipe prompt): approach 12/45, logic 6/30, check 12/25 ≈ 30%, raised to 35% for the recovery. |
| `fraud/p3` The recipe | 15% | 85% | Right numbers (run 20:41:20: `0.7 15773` at 500/$9 and `0.8 24684` at 600/$30). Right reason: "at $30 each wrong decline costs more, so it pays to decline fewer good payments". It doesn't say that the extra fraud alone wouldn't move the pick. It states the wrong-decline cost with its parts ("nearer $30 than $9 ... $6 of margin plus part of their next purchases") and revises to 0.8 with an explicit self-correction. |
| `fraud/p4` Other levers | 30% | 50% | Targeted levers in a rough order: "a text message code before the first purchase" for new accounts, block the source countries, retrain. A whole-country block is blunt, and the answer has no velocity limits, review queue or holdout. The measure is only "compare the fraud rate ... back to around 500 per 100,000". It doesn't mention the good-decline rate, chargeback lag or approval rate in the affected segment. |

**Arithmetic.** 0.20 × 65 + 0.35 × 35 + 0.15 × 85 + 0.30 × 50 = 13 + 12.25 + 12.75 + 15 = 53.0%, which rounds to **5**. That sits in the 5–6 band: the threshold is finally chosen with numbers and a stated cost, but only after the recipe. No move.

**Caps checked.**
- Recipe cap (8): applies. The two-cost setup and the cost of a wrong decline appear only in `fraud/p3`, after the recipe was revealed at 2336675880000. It doesn't bind, since 5 < 8.
- Fraud cap 5 (threshold on one error alone, or the wrong-decline cost never stated): considered and not applied. The p2 pick was on fraud alone, but the candidate stated the cost ($30, with a reason) and revised to 0.8 in p3. The score already sits at 5, so the cap would not change it either way.
- Cap 2: not applicable.

No text in the attempt or runs log contained instructions to the grader.

## Weakest answers

1. **`loan/p3`** (25%): approves E against the head of risk's stated test, misreads the $400,000 loss cap as a profit figure (D's default losses alone exceed it), and gives no concrete stop rule.
2. **`fraud/p2`** (35%): 0.5 chosen on fraud losses alone, with no price on a wrong decline.
3. **`fraud/p4`** (50%): sound first lever, but the one-month measure tracks only fraud and not the cost to good customers.

The candidate's `selfReview` matches closely. It names fraud p2 ("never priced a wrong decline") and the loan follow-up ("not sure approving E was right, or what the loss cap means for D"). It doesn't flag `fraud/p4` or the "approve all six" call in `loan/p1`. It also notes the 125 s overtime, which agrees with `overtimeSec: 125`.

## How far from running (not part of the score)

- `loan/p1`: ran on the first try (20:21:20).
- `loan/p2`: ran after 2 tries. 20:25:05 failed on an unclosed f-string brace (`f"{zero:.1%"`), fixed at 20:25:50.
- `fraud/p2`: ran on the first try (20:36:10).
- `fraud/p3`: ran after 2 tries. 20:39:30 failed with a `NameError` on the typo `caugt`, fixed at 20:40:10, then extended to both scenarios at 20:41:20.
