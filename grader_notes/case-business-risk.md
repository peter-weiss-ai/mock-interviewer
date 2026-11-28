# Answer key: Business-risk cases

Session `case-business-risk` · 30 minutes · 2 questions, 7 parts · no data files: every number is on the screen.

> This file holds the answers. Don't read it before taking the session.

Both questions are expected-value decisions. Each is scored on its own and the session score is the average of the
two, to one decimal. Every block below runs with the Python standard library alone, and the block after it is its
real output (`tests/test_reference_answers.py` checks them).

## How to score it

Use [rubric/SCORING.md](../rubric/SCORING.md) with these weights and caps.

| Question | Part | Weight in its question |
|---|---|---|
| Loan approval | `loan/p1` Should we approve more loans? (calculator) | 50% |
| | `loan/p2` The recipe in words (calculator) | 20% |
| | `loan/p3` The head of risk replies (spoken) | 30% |
| Fraud | `fraud/p1` Fraud is up 20%: what do you change? (spoken) | 20% |
| | `fraud/p2` Choose a threshold (calculator) | 35% |
| | `fraud/p3` The recipe in words (calculator) | 15% |
| | `fraud/p4` Other levers, and how you'd know (spoken) | 30% |

- **Capped at 8**, per question, if the expected-value setup appears only after the recipe part was shown.
- **Loan, capped at 5** if the bands are chosen on default rate or approval rate alone, with no expected profit per
  loan.
- **Fraud, capped at 5** if the threshold is chosen on one kind of error alone (most fraud caught, or fewest good
  customers declined), or the cost of a wrong decline is never stated.

The rules say to state what a wrong decision costs before choosing. Credit that order.

## Question 1: loan approval

Expected profit of one loan = (1 − default rate) × margin if repaid − default rate × $3,000. A band breaks even at
the default rate margin ÷ (margin + $3,000).

```python
bands = [  # band, applicants a month, default rate, margin if repaid
    ("A", 4200, 0.02, 250), ("B", 3600, 0.04, 300),
    ("C", 2800, 0.07, 380), ("D", 1500, 0.10, 520),
    ("E", 900, 0.14, 600), ("F", 600, 0.20, 800),
]
LOSS = 3000

def per_loan(d, margin):
    return (1 - d) * margin - d * LOSS

print("band  per loan  break-even  per month  default losses")
for band, n, d, m in bands:
    print(f"{band:4} {per_loan(d, m):9.2f} {m / (m + LOSS):11.1%}"
          f" {per_loan(d, m) * n:10,.0f} {d * n * LOSS:15,.0f}")

applicants = sum(n for _, n, _, _ in bands)
for label, keep in (("today, A to C", "ABC"), ("add D", "ABCD"),
                    ("add D and E", "ABCDE"), ("all six", "ABCDEF")):
    chosen = [b for b in bands if b[0] in keep]
    rate = sum(n for _, n, _, _ in chosen) / applicants
    profit = sum(per_loan(d, m) * n for _, n, d, m in chosen)
    print(f"{label:14} approval {rate:6.1%}, profit {profit:,.0f} a month")
```

```result
band  per loan  break-even  per month  default losses
A       185.00        7.7%    777,000         252,000
B       168.00        9.1%    604,800         432,000
C       143.40       11.2%    401,520         588,000
D       168.00       14.8%    252,000         450,000
E        96.00       16.7%     86,400         378,000
F        40.00       21.1%     24,000         360,000
today, A to C  approval  77.9%, profit 1,783,320 a month
add D          approval  89.0%, profit 2,035,320 a month
add D and E    approval  95.6%, profit 2,121,720 a month
all six        approval 100.0%, profit 2,145,720 a month
```

### Part 1: should we approve more loans? (50%)

- *Strong.* Leads with a call by band and states the costs first: a default costs $3,000, a good applicant turned
  away costs the margin. Every band is profitable on the pilot's rates, so the question is the cushion. Approve D:
  +$252,000 a month, a 10% default rate against a break-even of 14.8%. E only as a capped pilot: it clears
  break-even by 2.7 points. Not F: a 20% rate against a break-even of 21.1%, for $24,000 a month. Approval goes from
  77.9% to 89.0% with D. Says the D to F rates come from a 400-loan pilot, so they carry error, and that approved
  pilot loans are a selected sample.
- *Weak.* "Approve everything profitable" with no look at the cushion; a choice on default rate alone ("D is 10%, too
  risky"); no number.

**Wrong numbers, and the mistake behind each:**

| What the candidate printed | What happened |
|---|---|
| D earns $468 a loan | $520 × 0.9: the loss on defaults left out. |
| D earns $220 a loan | $520 − 0.1 × $3,000: the margin counted on the defaulted loans too. |
| Approval 77.9% "after" | Today's rate reported as the new one. |
| E and F as clear approvals at +$96 and +$40 | The arithmetic is right; the sensitivity is missing. Needs the cushion or the pilot error to reach 9–10. |

### Part 2: the recipe (20%)

The recipe gives the formula, so grade only that it was used correctly (the table above), which bands are chosen,
and what the numbers don't say: pilot error, a selected sample, defaults that move together in a downturn, and that
the margin is an average.

### Part 3: the head of risk replies (30%)

"If E's true default rate is 3 points higher than the pilot, I don't want us to have approved it. And finance caps
new-loan losses at $400,000 a month."

```python
from math import sqrt

for band, d, margin, n in (("D", 0.10, 520, 1500), ("E", 0.14, 600, 900)):
    se = sqrt(d * (1 - d) / 400)  # 400 pilot loans in the band
    breakeven = margin / (margin + 3000)
    print(f"{band}: se {100 * se:.1f} points; break-even is "
          f"{(breakeven - d) / se:.1f} standard errors above the pilot rate")
e_worse = (1 - 0.17) * 600 - 0.17 * 3000
print(f"E at 17%: {e_worse:+.0f} a loan, {e_worse * 900:+,.0f} a month")
print(f"D's expected default losses: {0.10 * 1500 * 3000:,.0f} a month")
print(f"D loans that fit under the cap: {400_000 / (0.10 * 3000):,.0f} of 1,500")
```

```result
D: se 1.5 points; break-even is 3.2 standard errors above the pilot rate
E: se 1.7 points; break-even is 1.5 standard errors above the pilot rate
E at 17%: -12 a loan, -10,800 a month
D's expected default losses: 450,000 a month
D loans that fit under the cap: 1,333 of 1,500
```

- *Strong.* The head of risk is right to worry about E: 3 points is under two standard errors of a 400-loan pilot,
  and at 17% E loses money. D is safe on that test (its break-even is 3.2 standard errors away). Then the cap: D's
  expected default losses alone are $450,000 a month, over $400,000, so D can't be approved in full if the cap means
  gross default losses. Either say so and approve about 1,333 of the 1,500, or state the other reading (losses net of
  the margin earned) as an assumption. E stays a pilot with a volume cap and a stop rule: pull it back if its early
  default rate passes about 16.7%, its break-even. Watch early delinquency (30 days past due) as the leading signal,
  since defaults take months, and give the decision a date.
- *Weak.* "Approve E, the expected value is positive"; no stop rule; the cap ignored.

## Question 2: fraud

Per 100,000 payments: 500 fraudulent and 99,500 good. Missed fraud = 500 × (1 − fraud caught); good payments
declined = 99,500 × the share declined. Cost = missed fraud × $80 + good declined × the cost of a wrong decline.

```python
table = [  # threshold, fraud caught, good payments declined
    (0.9, 0.42, 0.0005), (0.8, 0.61, 0.0020), (0.7, 0.74, 0.0060),
    (0.6, 0.84, 0.0150), (0.5, 0.91, 0.0320), (0.4, 0.95, 0.0600),
]

def costs(fraud, wrong_decline):
    good = 100_000 - fraud
    return {t: fraud * (1 - caught) * 80 + good * declined * wrong_decline
            for t, caught, declined in table}

print("threshold  missed  declined      $9     $20     $30")
for t, caught, declined in table:
    row = [costs(500, c)[t] for c in (9, 20, 30)]
    print(f"{t:9} {500 * (1 - caught):7.0f} {99_500 * declined:9.0f}"
          + "".join(f" {x:7,.0f}" for x in row))
for fraud, c in ((500, 6), (500, 9), (500, 20), (500, 30), (500, 60),
                 (600, 9), (600, 30)):
    by_t = costs(fraud, c)
    best = min(by_t, key=by_t.get)
    print(f"{fraud} fraud, ${c} wrong decline: best {best} at {by_t[best]:,.0f}")

rates = {t: (caught, declined) for t, caught, declined in table}

def same_cost(a, b, fraud):
    """The cost of a wrong decline at which thresholds a and b cost the same."""
    (caught_a, declined_a), (caught_b, declined_b) = rates[a], rates[b]
    return (fraud * 80 * (caught_b - caught_a)
            / ((100_000 - fraud) * (declined_b - declined_a)))

for a, b, fraud in ((0.7, 0.8, 500), (0.7, 0.8, 600), (0.8, 0.9, 500)):
    print(f"{a} and {b} cost the same at a wrong decline of "
          f"${same_cost(a, b, fraud):.2f} ({fraud} fraud)")
```

```result
threshold  missed  declined      $9     $20     $30
      0.9     290        50  23,648  24,195  24,693
      0.8     195       199  17,391  19,580  21,570
      0.7     130       597  15,773  22,340  28,310
      0.6      80      1492  19,832  36,250  51,175
      0.5      45      3184  32,256  67,280  99,120
      0.4      25      5970  55,730 121,400 181,100
500 fraud, $6 wrong decline: best 0.7 at 13,982
500 fraud, $9 wrong decline: best 0.7 at 15,773
500 fraud, $20 wrong decline: best 0.8 at 19,580
500 fraud, $30 wrong decline: best 0.8 at 21,570
500 fraud, $60 wrong decline: best 0.9 at 26,185
600 fraud, $9 wrong decline: best 0.7 at 17,848
600 fraud, $30 wrong decline: best 0.8 at 24,684
0.7 and 0.8 cost the same at a wrong decline of $13.07 (500 fraud)
0.7 and 0.8 cost the same at a wrong decline of $15.69 (600 fraud)
0.8 and 0.9 cost the same at a wrong decline of $50.92 (500 fraud)
```

### Part 1: fraud is up 20%: what do you change? (20%)

- *Strong.* Checks before moving anything. A count or a rate (did volume grow too)? Measured how: attempts,
  chargebacks (which lag 30 to 90 days) or dollars? Spread across the base, or concentrated in new accounts, a
  country, a card type, a merchant, an app version? Did anything change on our side: a release, a new product, a
  model or rule change, a broken data feed? Then the first move: the cheapest action aimed at where the rise is, and
  the threshold only once the cost of each error is known.
- *Weak.* "Lower the threshold" with nothing before it; "add more features".

### Part 2: choose a threshold (35%)

- *Strong.* States the cost of a wrong decline first, with its parts: $6 of lost margin plus some share of a
  customer's future value, and support cost. Anything from about $9 to $30 is defensible with a reason. Picks 0.7 or
  0.8 with the number behind it, and says what would change it: the cost of a wrong decline (0.7 and 0.8 swap at
  about $13), whether a declined customer can retry or verify, fraud stopped some other way, and that the table is
  one sample. Says the best threshold is not the one that catches the most fraud.
- **Wrong answers:**

| Choice | What happened |
|---|---|
| 0.4, "95% caught" | Optimized for fraud caught alone: 5,970 good customers declined per 100,000. |
| 0.9 | Optimized for fewer declines alone. Right only if a wrong decline costs more than about $51. |
| "50 fraud declined" at 0.9 | The good-payments column read as fraud. |

### Part 3: the recipe (15%)

At $9 the lowest cost is 0.7 ($15,773). With 600 fraudulent payments and a $30 wrong decline it is 0.8 ($24,684).
Does the choice move? Yes, from 0.7 to 0.8, but because a wrong decline now costs $30 instead of $9, not because of
the extra fraud: at $9, 0.7 is still best with 600 fraudulent payments ($17,848), and at $30, 0.8 is best with 500
and with 600. A strong one-sentence reason: the threshold follows the ratio of the two costs; more fraud does favor
the lower threshold (0.7 overtakes 0.8 below $15.69 a wrong decline with 600 fraud, against $13.07 with 500), but
not by enough to change the pick at either cost.

### Part 4: other levers (30%)

- *Strong.* Aimed at the segment where the rise is, in an order tied to cost and speed: step-up verification (a
  one-time code) for new accounts, limits and velocity checks on new cards, a hold on first payouts, a review queue
  for the middle of the score range, a rule for the new pattern, and retraining with the new fraud labels. How to
  tell in a month: fraud per 100,000 payments and chargeback-confirmed fraud (with its lag), the good-decline rate and
  complaints, approval in the affected segment, and a holdout for the new rule.
- *Weak.* The threshold again; "more machine learning".

## Anchors (each question)

| Score | Loan approval | Fraud |
|---|---|---|
| 9–10 | Costs stated first, a call by band, the cushion, the pilot's error, the cap, a stop rule. | Diagnosis before action, both costs stated before the choice, a threshold with its number and what would change it, targeted levers with a measure. |
| 7–8 | The right call with one gap: no stop rule, or the cap missed. | One gap: no diagnosis first, or a cost stated without a reason. |
| 5–6 | Expected value set up, but the call ignores its uncertainty, or slips change the call. | Threshold chosen with numbers, but the wrong-decline cost is assumed silently. |
| 3–4 | Approval rate or default rate reasoning, a little arithmetic. | Threshold chosen on one error type. |
| 1–2 | No expected-value setup. | No structure. |
