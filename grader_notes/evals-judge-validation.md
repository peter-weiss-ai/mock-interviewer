# Answer key: LLM-judge validation

Session `evals-judge-validation` · 19 minutes · 1 question, 4 parts (3 spoken, 1 calculator) · no data files.

> This file holds the answers. Don't read it before taking the session.

A teammate built an LLM judge for one criterion ("is everything in the answer supported by the article it cites?")
and reports that it agrees with two human labelers 90% of the time. The question is built around one trap: when
most answers pass, a judge that always says "pass" also agrees 90% of the time. Every block below runs with the
Python standard library alone, and the block after it is its real output (`tests/test_reference_answers.py` checks
them).

## How to score it

Use [rubric/SCORING.md](../rubric/SCORING.md) with these weights and caps.

Each part has a Points table: score each point as full, half or none and add them up; where the anchors and the points disagree, the anchors decide the band (SCORING.md step 2, item 3).

| Part | Weight |
|---|---|
| `judge/main` Is the judge good enough? (spoken) | 20% |
| `judge/f1` The table behind the 90% (spoken) | 30% |
| `judge/f2` What the judge would report (calculator) | 25% |
| `judge/f3` What you do next (spoken) | 25% |

- **Capped at 2** if the 90% is accepted as evidence that the judge works and the rest of the answer builds on it.
- **Capped at 5** if the judge's catch rate (the share of real failures it flags) is never computed, because
  agreement or precision is reported in its place, and the candidate doesn't notice.

## Part 1: is the judge good enough? (20%)

- *Strong.* "Not on this evidence", first, with the reason: agreement depends on how common failures are, and at a
  low failure rate a judge that always passes scores high. Writes the question to ask (how many of the labeled
  answers failed?) and an assumption (about 10%). Asks for the confusion table, the share of real failures the judge
  flags (sensitivity, or true-positive rate) and the share of good answers it passes (specificity), and how many
  human failures those rest on. Also credit: how well the two humans agree with each other (the ceiling for any
  judge), and whether the labeled answers look like production.
- *Weak.* "90% is pretty good"; "we need a bigger sample" and nothing else; "use kappa" with no explanation.

**Points** (out of 100):

| Point | Points | Full / half / none |
|---|---|---|
| The call first | 15 | Full: "not on this evidence" (or no) in the first line. Half: the call comes last, or hedged. None: no call, or yes. |
| Why agreement misleads | 30 | Full: agreement depends on how common failures are, and a judge that always passes scores high. Half: "agreement can mislead", or kappa explained as chance-corrected, with no always-pass argument. None: missing, or "use kappa" alone. |
| The question to ask and an assumption | 15 | Full: how many of the labeled answers failed, with an assumed rate (about 10%). Half: one of the two. None: neither. |
| The table and the two rates | 20 | Full: the confusion table, the share of real failures flagged and the share of good answers passed. Half: the table or one rate. None: "we need a bigger sample" and nothing else. |
| How many failures they rest on | 10 | Full: how many human failures the rates rest on. Half: the sample size only. None: missing. |
| Human ceiling and production fit | 10 | Full: how well the two humans agree with each other, and whether the labeled answers look like production. Half: one of the two. None: neither. |

## Part 2: the table behind the 90% (30%)

| | Humans said fail | Humans said pass | Total |
|---|---|---|---|
| Judge said fail | 6 | 6 | 12 |
| Judge said pass | 14 | 174 | 188 |
| Total | 20 | 180 | 200 |

```python
from math import sqrt
from statistics import NormalDist

z = NormalDist().inv_cdf(0.975)

def wilson(x, n):
    p = x / n
    center = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return center - half, center + half

both_fail, judge_only, human_only, both_pass = 6, 6, 14, 174
human_fail = both_fail + human_only   # 20
human_pass = judge_only + both_pass   # 180
total = human_fail + human_pass

print(f"agreement             {(both_fail + both_pass) / total:.1%}")
print(f"a judge that always passes agrees {human_pass / total:.1%}")
for name, x, n in (("caught (sensitivity) ", both_fail, human_fail),
                   ("passed (specificity) ", both_pass, human_pass)):
    low, high = wilson(x, n)
    print(f"{name} {x}/{n} = {x / n:.1%}, 95% interval {low:.0%} to {high:.0%}")
print(f"precision of a fail   {both_fail}/{both_fail + judge_only}"
      f" = {both_fail / (both_fail + judge_only):.0%}")
print(f"passes that are right {both_pass}/{both_pass + human_only}"
      f" = {both_pass / (both_pass + human_only):.1%}")
```

```result
agreement             90.0%
a judge that always passes agrees 90.0%
caught (sensitivity)  6/20 = 30.0%, 95% interval 15% to 52%
passed (specificity)  174/180 = 96.7%, 95% interval 93% to 98%
precision of a fail   6/12 = 50%
passes that are right 174/188 = 92.6%
```

1. **What the table says that "90% agreement" didn't.** The agreement is almost all easy passes. The judge flags 6
   of the 20 real failures, 30%, and misses 14. It passes 174 of 180 good answers, 96.7%. Report those two numbers
   in place of 90%, and say that the first rests on only 20 failures (its interval runs from about 15% to 52%).
   Precision (half of what it flags is fine) is worth a mention.
2. **Good enough to replace hand-labeling?** No: "it misses 7 of 10 real failures".

**Wrong answers, and the mistake behind each number:**

| What the candidate says | What happened |
|---|---|
| "It catches 90%" | Agreement reported again. If the rest builds on it, the cap of 2 applies. |
| Catches 6 ÷ 12 = 50% | That is precision (of what it flagged, how much was really bad), not the share of failures caught. |
| Catches 14 ÷ 20 = 70% | The miss rate read as the catch rate. |
| Passes good answers 174 ÷ 188 = 92.6% | That is the share of its passes that are right (negative predictive value), not the share of good answers it passes. |
| "It needs 90% on both", with nothing about the 20 | Misses that the failure count is the thin part. |

**Points** (out of 100):

| Point | Points | Full / half / none |
|---|---|---|
| 1. Share of real failures caught | 35 | Full: 6 of 20, 30% (misses 14). Half: the 20 failures as the denominator, with a slip. None: 50% (precision), 70% (the miss rate) or 90%. |
| 1. Share of good answers passed | 20 | Full: 174 of 180, 96.7%. Half: the 180 as the denominator, with a slip. None: 92.6% (174 ÷ 188), or missing. |
| 1. Where the 90% comes from | 10 | Full: almost all of it is the 174 easy passes (a judge that always passes also agrees 90%). Half: "agreement misleads", not tied to the table. None: the 90% kept as the headline. |
| 1. The 20 failures are thin | 15 | Full: the catch rate rests on 20 failures, with its interval or a rough range (about 15% to 52%). Half: the 20 named as thin, with no range. None: "it needs 90% on both", with nothing about the 20. |
| 1. Precision | 5 | Full: 6 of 12 flags are real, so half of what it flags is fine. Half: precision named, no number. None: missing, or given as the catch rate. |
| 2. The call | 15 | Full: "No" in one sentence, with the reason (it misses 7 of 10 real failures). Half: "No" with no reason, or not in one sentence. None: yes, or no call. |

## Part 3: what the judge would report (25%)

Two releases of 1,000 answers. In truth A fails on 10% and B on 20%. The judge flags 30% of real failures and 6 of
180 (3.3%) good answers.

```python
caught_share = 6 / 20      # of real failures, flagged
false_flag_share = 6 / 180  # of good answers, flagged anyway

for release, true_rate in (("A", 0.10), ("B", 0.20)):
    failures = 1000 * true_rate
    good = 1000 - failures
    caught = caught_share * failures
    false_flags = false_flag_share * good
    flagged = caught + false_flags
    print(f"{release}: true {true_rate:.0%}, reported {flagged / 1000:.1%}"
          f" ({caught:.0f} real + {false_flags:.1f} false),"
          f" real share of flags {caught / flagged:.0%}")
    corrected = ((flagged / 1000 - false_flag_share)
                 / (caught_share - false_flag_share))
    print(f"   corrected back: {corrected:.0%}")
```

```result
A: true 10%, reported 6.0% (30 real + 30.0 false), real share of flags 50%
   corrected back: 10%
B: true 20%, reported 8.7% (60 real + 26.7 false), real share of flags 69%
   corrected back: 20%
```

1. A is reported at **6.0%** and B at **8.7%**, against true rates of 10% and 20%.
2. Of A's flags, **50%** are real failures.
3. What it means: the judge ranks the releases the right way round but squeezes a 10-point gap into 2.7 points, and
   both levels are wrong. Comparing releases with it works only if the same judge is used the same way each time and
   the gap is read against its noise. Finding failures to fix with it is poor: it finds 3 in 10 of them, and half
   of what it hands over is fine. Credit the correction (true rate = (reported − 3.3%) ÷ (30% − 3.3%)), with the
   caveat that it is only as good as two rates measured on 20 failures.

**Wrong numbers, and the mistake behind each:**

```python
caught_share, false_flag_share = 6 / 20, 6 / 180
for release, true_rate in (("A", 0.10), ("B", 0.20)):
    failures = 1000 * true_rate
    no_false = caught_share * failures
    all_1000 = caught_share * failures + false_flag_share * 1000
    print(f"{release}: true positives only {no_false / 1000:.1%};"
          f" false flags on all 1,000 {all_1000 / 1000:.1%},"
          f" real share {caught_share * failures / all_1000:.1%}")
```

```result
A: true positives only 3.0%; false flags on all 1,000 6.3%, real share 47.4%
B: true positives only 6.0%; false flags on all 1,000 9.3%, real share 64.3%
```

| Result | What happened |
|---|---|
| A 10% and B 20% | The judge treated as perfect: the true rates reported as what it would say. |
| A 3.0% and B 6.0% | Only the catch rate applied; the false flags forgotten. |
| A 6.3% and B 9.3%, real share 47% | The false-flag rate applied to all 1,000 answers instead of the 900 (or 800) good ones. The right idea with a small slip. |
| Real share 30% | The catch rate used in place of precision. |
| Real share 100% | False flags ignored. |

**Points** (on the setup written above the code; the code itself earns nothing, and a dash means no half credit):

| Share | Point | Points | Full / half / none |
|---|---|---|---|
| Approach and assumptions (45) | Flags from two sources | 15 | Full: reported = (catch rate × real failures + false-flag rate × good answers) ÷ 1,000, with 6/20 and 6/180 from the table. Half: one of the two terms. None: the true rates taken as what the judge reports. |
| | The good answers, not all 1,000 | 5 | Full: false flags on the 900 good answers in A and the 800 in B. Half: right for one release. None: on all 1,000. |
| | Real share of flags | 5 | Full: real flags ÷ all flags. Half: —. None: the catch rate, or false flags left out. |
| | What it means for comparing releases | 10 | Full: the right order, but the 10-point gap shrinks to 2.7 and both levels are wrong, so compare only with the same judge used the same way, against its noise. Half: the order or the shrunken gap, with no condition for using it. None: "fine for comparing", or missing. |
| | What it means for finding failures | 10 | Full: poor: it finds 3 in 10 failures, and half of what it flags is fine. Half: one of the two. None: "good for finding failures", or missing. |
| Logic (30) | A reported | 10 | Full: 6.0%. Half: 6.3% (false flags on all 1,000). None: 10% or 3.0%. |
| | B reported | 10 | Full: 8.7%. Half: 9.3%. None: 20% or 6.0%. |
| | A's real share | 10 | Full: 50%. Half: 47% (from the 6.3%). None: 30% (the catch rate) or 100% (false flags ignored). |
| Check (25) | The counts add up | 10 | Full: real and false flags as counts for each release (A: 30 + 30 = 60 of 1,000), adding up to the reported rate. Half: one release only, or a check only named. None: rates with no counts. |
| | The correction back | 15 | Full: true rate = (reported − 3.3%) ÷ (30% − 3.3%) gives back 10% and 20%, with the caveat that both rates rest on 20 failures. Half: the correction with no caveat, or only named. None: missing. |

## Part 4: what you do next (25%)

1. **First look, and what to change.** Read the 14 misses and the 6 false flags and find the pattern: a claim that
   is half supported, a number, a claim from a different article. Then make the criterion more specific, judge one
   claim at a time, add examples drawn from the misses, and ask for the reason before the verdict.
2. **Checking the change without fooling yourself.** Split the human labels: a development set to tune on and a test
   set that is never looked at while tuning (fresh labels are better still). The test set needs enough *failures*,
   because the catch rate rests on failures alone:

```python
from math import sqrt

failure_rate, assumed_catch = 0.10, 0.80
for failures in (20, 50, 100):
    labels = failures / failure_rate
    se = sqrt(assumed_catch * (1 - assumed_catch) / failures)
    print(f"{failures:3} failures: about {labels:,.0f} labeled answers,"
          f" catch-rate standard error {100 * se:.1f} points")
```

```result
 20 failures: about 200 labeled answers, catch-rate standard error 8.9 points
 50 failures: about 500 labeled answers, catch-rate standard error 5.7 points
100 failures: about 1,000 labeled answers, catch-rate standard error 4.0 points
```

   Credit a smaller plan (100 to 200 new labels) when the candidate says what it does to the interval and proposes to
   find likely failures first and label extra of them. The two support leads label; a share is labeled by both, to
   measure their agreement, with disagreements settled by a third reading. Report both rates with intervals on the
   test set, and recheck on a fresh sample when the model or the prompt changes.
3. **The bar, and the line to send.** A named bar: for example a catch rate of at least 80% (or at least as high as
   one human against the other) and at least 90% of good answers passed, on the held-out set, with the low end of the
   interval above a stated floor. The line in place of "agrees 90%": "The judge catches 30% of real failures and
   passes 97% of good answers (20 failures, 180 passes): not ready to replace hand-labeling," followed by the new
   figures once the fix is tested.

- *Weak.* "Get more labels"; "use a bigger model as the judge"; "aim for 95% agreement"; no number of failures;
  tuning and testing on the same labels.

**Points** (out of 100):

| Point | Points | Full / half / none |
|---|---|---|
| 1. Read the errors first | 10 | Full: the 14 misses and the 6 false flags, for a pattern (a half-supported claim, a number, a claim from another article). Half: the misses or the false flags only, or no pattern named. None: changes the judge without looking. |
| 1. Changes drawn from them | 10 | Full: changes tied to the pattern: a more specific criterion, one claim at a time, examples from the misses, the reason before the verdict. Half: a prompt change not tied to the misses. None: "use a bigger model as the judge" alone. |
| 2. A held-out test set | 15 | Full: tune on a development set, test on one never looked at while tuning (or on fresh labels). Half: a split, with no rule against looking. None: tuning and testing on the same labels. |
| 2. Enough failures | 20 | Full: a number of failures and why (the catch rate rests on failures alone), for example 50 to 100, so 500 to 1,000 labels at 10%; or 100 to 200 new labels, with what that does to the interval and extra labels on likely failures. Half: a number of labels with no link to failures, or the smaller plan missing one of its two parts. None: "get more labels", no number. |
| 2. Who labels | 10 | Full: the two support leads, a share labeled by both to measure their agreement, disagreements settled by a third reading. Half: the labelers named, no overlap. None: not said. |
| 2. Report and recheck | 5 | Full: both rates with intervals on the test set, and a recheck on a fresh sample when the model or the prompt changes. Half: one of the two. None: neither. |
| 3. A named bar | 20 | Full: a catch rate (for example at least 80%, or as high as one human against the other) and a share of good answers passed (for example 90%), on the held-out set, with the low end of the interval above a stated floor. Half: one rate only, or no interval. None: "aim for 95% agreement", or no number. |
| 3. The line to send | 10 | Full: the two rates with their counts and the call ("catches 30% of real failures and passes 97% of good answers (20 failures, 180 passes): not ready"). Half: the rates without the counts or without the call. None: agreement again. |

## Anchors

| Score | What it looks like here |
|---|---|
| 9–10 | Rejects the 90% with the always-pass argument; 30% and 96.7%; 6.0%, 8.7% and the 50%; a held-out test with a stated number of failures, human-to-human agreement and a bar. |
| 7–8 | The two rates and the reported rates right, with one gap: a vague bar, or no count of failures. |
| 5–6 | Sees that agreement misleads, but computes the wrong thing (precision as the catch rate), or slips in the 1,000-answer arithmetic and doesn't notice. |
| 3–4 | Only the general point that agreement can mislead, with no numbers that land. |
| 1–2 | Accepts the 90%. |
