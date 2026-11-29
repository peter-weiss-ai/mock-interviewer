# Answer key: Confidence interval for a proportion

Session `stats-proportion-interval` · 16 minutes · 1 question, 3 parts · no data file: the counts are on the screen.
Control: 120 of 2,000 users placed a first order within 7 days. Treatment: 150 of 2,000.

> This file holds the answers. Don't read it before taking the session.

Every block below runs with the Python standard library alone, and the block after it is its real output
(`tests/test_reference_answers.py` checks them). A candidate would more often write `scipy.stats.norm.ppf(0.975)`;
it gives the same 1.96.

## How to score it

Use [rubric/SCORING.md](../rubric/SCORING.md) with these weights and caps.

Each part has a Points table: score each point as full, half or none and add them up; where the anchors and the points disagree, the anchors decide the band (SCORING.md step 2, item 3).

| Part | Weight |
|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% |
| `intervals/p2` The recipe in words, then the launch call (calculator) | 25% |
| `intervals/f1` Same code, a rarer event (spoken) | 25% |

- **Capped at 8** if the first standard error appears only after part 2 shows the recipe. Compare the times in the
  runs log, and part 1's `atReveal` snapshot, with part 2's reveal.
- **Capped at 5** if the final interval for the lift is one of the wrong ones below and the candidate builds the
  launch call on it without questioning it.

The question this session asks is whether the candidate can build a standard error from memory, and then read an
interval that just includes zero as a decision rather than as "significant or not".

## Part 1: two intervals, cold (50%)

**Reference answer.** Each group keeps its own rate. The groups are independent, so the variance of the difference
is the sum of the two variances.

```python
from math import sqrt
from statistics import NormalDist

z = NormalDist().inv_cdf(0.975)  # 1.96

def rate_and_se(x, n):
    p = x / n
    return p, sqrt(p * (1 - p) / n)

# 1. control on its own
p_c, se_c = rate_and_se(120, 2000)
print(f"control {p_c:.2%}, se {100 * se_c:.3f} points")
print(f"  95% interval {p_c - z * se_c:.2%} to {p_c + z * se_c:.2%}")

# 2. the lift: treatment minus control
p_t, se_t = rate_and_se(150, 2000)
lift = p_t - p_c
se = sqrt(se_c ** 2 + se_t ** 2)
print(f"lift {100 * lift:+.2f} points, se {100 * se:.3f} points")
print(f"  95% interval {100 * (lift - z * se):+.2f}"
      f" to {100 * (lift + z * se):+.2f} points")
p_value = 2 * (1 - NormalDist().cdf(lift / se))
print(f"  z = {lift / se:.2f}, two-sided p = {p_value:.3f}")
print(f"  relative lift {lift / p_c:+.0%}, interval "
      f"{(lift - z * se) / p_c:+.0%} to {(lift + z * se) / p_c:+.0%}")
```

```result
control 6.00%, se 0.531 points
  95% interval 4.96% to 7.04%
lift +1.50 points, se 0.793 points
  95% interval -0.05 to +3.05 points
  z = 1.89, two-sided p = 0.059
  relative lift +25%, interval -1% to +51%
```

**What earns credit.**

- *Setup (the graded part).* The standard error of one rate is √(p(1 − p) ÷ n), with p the group's own rate. The
  standard error of a difference of independent rates is the square root of the sum of the squares. 1.96 for 95%.
  Checks that the normal approximation is fair here: 120 and 150 events, far more than the usual 10.
- *Reading.* Control's interval is about ±1 point around 6%. The lift's interval runs from just below zero to about +3
  points: the result is suggestive, not conclusive at the 95% bar.
- A right interval with no setup written above the code earns the logic share only.

**Wrong answers, and the mistake behind each number** (intervals for the lift, in points):

```python
from math import sqrt

p_c, p_t, n = 120 / 2000, 150 / 2000, 2000
lift = p_t - p_c
se_c = sqrt(p_c * (1 - p_c) / n)
se_t = sqrt(p_t * (1 - p_t) / n)
se = sqrt(se_c ** 2 + se_t ** 2)
pooled = (120 + 150) / (2 * n)

def show(mistake, half_width):
    low, high = 100 * (lift - half_width), 100 * (lift + half_width)
    print(f"{low:+7.2f} to {high:+6.2f}  {mistake}")

show("right: own rates, squares added", 1.96 * se)
show("5% of the lift as the margin", 0.05 * lift)
show("control's standard error only", 1.96 * se_c)
show("treatment's standard error only", 1.96 * se_t)
show("one rate over all 4,000 users", 1.96 * sqrt(pooled * (1 - pooled) / (2 * n)))
show("1.645 in place of 1.96 (90%)", 1.645 * se)
show("the two standard errors added", 1.96 * (se_c + se_t))
show("no square root", 1.96 * (se_c ** 2 + se_t ** 2))
show("no division by n", 1.96 * sqrt(p_c * (1 - p_c) + p_t * (1 - p_t)))
show("pooled rate, the test's formula", 1.96 * sqrt(pooled * (1 - pooled) * 2 / n))
```

```result
  -0.05 to  +3.05  right: own rates, squares added
  +1.42 to  +1.57  5% of the lift as the margin
  +0.46 to  +2.54  control's standard error only
  +0.35 to  +2.65  treatment's standard error only
  +0.72 to  +2.28  one rate over all 4,000 users
  +0.20 to  +2.80  1.645 in place of 1.96 (90%)
  -0.70 to  +3.70  the two standard errors added
  +1.49 to  +1.51  no square root
 -68.01 to +71.01  no division by n
  -0.06 to  +3.06  pooled rate, the test's formula
```

Six of the wrong intervals exclude zero and turn a borderline result into a clear win; that is why the cap exists.
The last line is close to right: pooling both groups into one rate is the standard error for the test of "no
difference", not for an interval around the lift. With equal groups and close rates it moves the ends by a hundredth
of a point, so only the code shows it: one sentence of feedback, not a lost mark. Comparing the two groups' separate
intervals (4.96 to 7.04% against 6.35 to 8.65%) and calling "overlap, so no difference" is not a test: two intervals
can overlap while the difference is clearly not zero.

**Points.** Scored on the setup written above the code; the code itself earns nothing.

| Group | Point | Points | Full / half / none |
|---|---|---|---|
| Approach (45) | Standard error of one rate: √(p(1 − p) ÷ n), with the group's own rate | 15 | Full: the formula, written. Half: "the binomial standard error", no formula. None: missing, or a margin that is not a standard error. |
| Approach (45) | Standard error of the lift: the groups are independent, so square the two, add, take the root | 15 | Full: said, with own rates or a pooled rate (pooling is feedback, not a lost mark). Half: both groups combined the wrong way (standard errors added, one rate over all 4,000). None: one group's only, no square root, or missing. |
| Approach (45) | 1.96 for 95% | 5 | Full: 1.96, or `norm.ppf(0.975)`. Half: a z with no value. None: 1.645, or no multiplier. |
| Approach (45) | The normal approximation is fair: 120 and 150 events, far more than the usual 10 | 10 | Full: said, with the counts. Half: the approximation named, counts not checked. None: not mentioned. |
| Logic (30) | Control's interval as meant: 6% ± about 1 point (4.96% to 7.04%) | 10 | Full: the code as meant gives it. Half: right method, one wrong number (1.645). None: a wrong method, or no interval. |
| Logic (30) | The lift's interval as meant: +1.50 points, −0.05 to +3.05 (pooled: −0.06 to +3.06) | 20 | Full: the code as meant gives it. Half: right method, one wrong number (1.645). None: any other wrong interval above, or none. |
| Check (25) | Reads the lift's interval: leans positive but just includes zero, so suggestive, not conclusive at 95% | 15 | Full: both halves. Half: "includes zero, not significant" and no more. None: a clear win or a clear null, or "the intervals overlap, so no difference". |
| Check (25) | A sanity check on the numbers: control about ±1 point around 6%, or a z or p (1.89, 0.059) that agrees with an interval just reaching zero | 10 | Full: run and read. Half: named only. None: no check. |

## Part 2: the recipe, then the launch call (25%)

The part prints the recipe in words: the standard error of one rate, the square root of the sum of squares, and
plus or minus about 1.96 standard errors. The arithmetic is the reference above. What is graded here is the call.

**There is no single right call, but there are right ways to make it.**

- *Strong.* Leads with a decision and ties it to the cost of being wrong: the interval leans positive (best estimate
  +1.5 points, +25% relative) but can't rule out no effect. If the change is cheap and easy to reverse and the
  guardrails are flat, launch with a holdback; if it is costly or hard to undo, run a test sized for it. Says what
  would change the call: a guardrail moving, a bigger sample that still straddles zero, the effect fading after the
  first week.
- *Also credit.* Knows roughly how much more data it would take, and that topping up this test after seeing the
  result is peeking, so the extra users should come from a planned extension or a new test:

```python
from math import ceil
from statistics import NormalDist

p_c, p_t = 0.06, 0.075
lift = p_t - p_c
var = p_c * (1 - p_c) + p_t * (1 - p_t)
z_a = NormalDist().inv_cdf(0.975)
z_b = NormalDist().inv_cdf(0.80)
print("users per group, 80% power at +1.5 points:",
      ceil((z_a + z_b) ** 2 * var / lift ** 2))
print("users per group where this interval would clear zero:",
      ceil((z_a / lift) ** 2 * var))
```

```result
users per group, 80% power at +1.5 points: 4388
users per group where this interval would clear zero: 2148
```

- *Weak.* "p is above 0.05, so it doesn't work" (no evidence of an effect is not evidence of none); "25% better,
  ship it" with no interval; "it depends" with no call; a confident launch built on one of the wrong intervals.

**Points.** Scored on the setup and the call written above the code; the code itself earns nothing.

| Group | Point | Points | Full / half / none |
|---|---|---|---|
| Approach (45) | A decision first: launch, launch with a holdback, run a test sized for it, or don't launch | 20 | Full: leads with one call. Half: a call, but last or split two ways. None: "it depends" with no call. |
| Approach (45) | Tied to the cost of being wrong: cheap, easy to reverse and flat guardrails, launch with a holdback; costly or hard to undo, a test sized for it | 25 | Full: the condition and how it moves the call. Half: cost or guardrails named, not tied to the call. None: not mentioned. |
| Logic (30) | The lift and its interval as meant, in points: +1.50, −0.05 to +3.05 | 10 | Full: printed here, or already right in part 1. Half: right method, one wrong number. None: a wrong interval, or none. |
| Logic (30) | The call rests on what the interval shows: leans positive (+1.5 points, +25% relative) but can't rule out no effect | 20 | Full: both sides weighed. Half: one side only. None: "p is above 0.05, so it doesn't work", "25% better, ship it", or a launch on a wrong interval. |
| Check (25) | What would change the call: a guardrail moving, a bigger sample that still straddles zero, the effect fading after the first week | 15 | Full: one or more, concrete. Half: a vague one ("if the numbers change"). None: nothing. |
| Check (25) | More data, sized and planned: about 4,400 per group for 80% power at +1.5 points (about 2,150 to clear zero), from a planned extension or a new test, since topping up this one is peeking | 10 | Full: a rough size and the peeking point. Half: one of the two. None: neither. |

## Follow-up: same code, a rarer event (25%)

The screen shows the same code run on 3 of 400 against 9 of 400: control 0.75% (interval −0.10% to 1.60%),
treatment 2.25% (0.80% to 3.70%), lift +1.50 points (−0.18 to +3.18).

- *Strong.* No, don't trust these intervals. The formula leans on a normal approximation that needs enough events in
  each group, and there are 3 and 9. The symptom is on the screen: control's interval goes below zero, and a rate
  can't. What to do: get more data, or use an interval built for small counts and say so. The candidate needn't name
  one, but if they do, these are the numbers:

```python
from math import comb, sqrt
from statistics import NormalDist

z = NormalDist().inv_cdf(0.975)

def wilson(x, n):
    p = x / n
    center = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return center - half, center + half

def at_least(x, n, p):  # P(X >= x) for X ~ Binomial(n, p)
    return 1 - sum(comb(n, i) * p ** i * (1 - p) ** (n - i)
                   for i in range(x))

def exact(x, n, alpha=0.05):  # Clopper-Pearson, by bisection
    lo, hi = 0.0, x / n
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if at_least(x, n, mid) < alpha / 2 else (lo, mid)
    low = lo
    lo, hi = x / n, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 1 - at_least(x + 1, n, mid) > alpha / 2 else (lo, mid)
    return low, lo

def fisher_two_sided(a, n1, c, n2):
    k, total = a + c, n1 + n2
    prob = lambda x: comb(n1, x) * comb(n2, k - x) / comb(total, k)
    cut = prob(a) * (1 + 1e-9)
    return sum(prob(x) for x in range(0, min(n1, k) + 1) if prob(x) <= cut)

for name, x in (("control", 3), ("treatment", 9)):
    w, e = wilson(x, 400), exact(x, 400)
    print(f"{name}: Wilson {w[0]:.2%} to {w[1]:.2%}, "
          f"exact {e[0]:.2%} to {e[1]:.2%}")
print(f"Fisher's exact test, two-sided p = {fisher_two_sided(3, 400, 9, 400):.2f}")
```

```result
control: Wilson 0.26% to 2.18%, exact 0.15% to 2.18%
treatment: Wilson 1.19% to 4.22%, exact 1.03% to 4.23%
Fisher's exact test, two-sided p = 0.14
```

- *Weak.* "The interval includes zero, so it's not significant", and nothing else. That reads the output without
  questioning it.

**Points.**

| Point | Points | Full / half / none |
|---|---|---|
| The call first: no, don't trust these intervals | 15 | Full: leads with it. Half: doubts them, no clear call. None: trusts them. |
| Why: the formula leans on a normal approximation that needs enough events in each group, and there are 3 and 9 | 35 | Full: the approximation and the counts. Half: "the sample is too small", not tied to the event counts. None: no reason. |
| The symptom on the screen: control's interval goes below zero, and a rate can't | 25 | Full: points to it and says why it's impossible. Half: the intervals called odd or too wide, not the negative end. None: not noticed. |
| What to do: get more data, or use an interval built for small counts, and say so | 25 | Full: either, with why; naming one (Wilson, exact) isn't needed. Half: a vague fix ("use another test"). None: nothing, or "includes zero, so not significant" and stop. |

## Anchors

| Score | What it looks like here |
|---|---|
| 9–10 | Both intervals set up unaided in part 1, a reasoned call with what would change it, and the small-count problem caught in the follow-up. |
| 7–8 | Needed the recipe, then finished the arithmetic and made a reasoned call; or unaided intervals with a thin call. |
| 5–6 | A right interval read only as "not significant", or one of the wrong intervals noticed and fixed late. |
| 3–4 | A wrong interval kept to the end, with a call that rests on it. |
| 1–2 | No interval by the end of part 2. |
