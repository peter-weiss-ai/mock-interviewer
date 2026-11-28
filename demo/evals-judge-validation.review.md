# LLM-judge validation

A sample review of a made-up candidate's attempt, written the way a review of your own attempt would be. **7/10** in
18:20 of 19 minutes. The main trap was caught in the first sentence: 90% agreement means little when nine answers in
ten pass. What held the score back was arithmetic around the table: one of the two rates in follow-up 1 is the wrong
quantity, and follow-up 2 applies the false-flag rate to every answer instead of the good ones. The score file beside
this review shows the arithmetic.

## Is the judge good enough?
**The question:** The teammate says the judge agrees with the human labels 90% of the time. Is it good enough, and
what would you need to see?
**Solution**
Not on this evidence. Agreement depends on how common failures are: if about 10% of answers fail, a judge that always
says "pass" also agrees 90% of the time and catches nothing. Ask how many labeled answers failed (assume about 10%),
then ask for the confusion table and two rates: the share of real failures the judge flags, and the share of good
answers it passes, with how many failures the first rests on. Also ask how well the two humans agree with each other,
since no judge can beat that, and whether the labeled answers look like production.

**Why it's right**
A single agreement number mixes two very different jobs, passing good answers and catching bad ones, and is dominated
by whichever is more common. Splitting it shows the job that matters for a release check.

**What you did:** right call and the right reason, in the first sentence.
- The always-pass argument and the request for the two-by-two table were exactly what the question was after.
- Two things would complete it: how well the two support leads agree with each other, which sets the ceiling, and
  whether the 200 labeled answers look like production traffic.

## The table behind the 90%
**The question:** What does the table say that "90% agreement" didn't, and is the judge good enough to replace
hand-labeling?
**Solution**
The judge flags 6 of the 20 real failures (30%) and passes 174 of the 180 good answers (96.7%). Report those two in
place of 90%, and say that the 30% rests on 20 failures, so its interval is wide. Not good enough: it misses 7 of 10
real failures.

```python
both_fail, judge_only, human_only, both_pass = 6, 6, 14, 174
human_fail = both_fail + human_only   # column total: 20
human_pass = judge_only + both_pass   # column total: 180
print(f"failures caught    {both_fail}/{human_fail} = {both_fail / human_fail:.1%}")
print(f"good answers passed {both_pass}/{human_pass} = {both_pass / human_pass:.1%}")
print(f"passes that are right {both_pass}/{both_pass + human_only}"
      f" = {both_pass / (both_pass + human_only):.1%}  (a different question)")
```

```result
failures caught    6/20 = 30.0%
good answers passed 174/180 = 96.7%
passes that are right 174/188 = 92.6%  (a different question)
```

**Why it's right**
Both rates take the humans' labels as the truth, so their denominators are the humans' column totals: 20 failures
and 180 passes. Dividing by the judge's row totals (12 flagged, 188 passed) answers a different question: when the
judge says something, how often is it right.

**What you did:** 30% caught, right; the second rate, 92.6%, is the wrong quantity.
- "of the 188 answers the judge passed, 174 were really fine" divides by the judge's passes. The share of good answers
  it passes is 174 of 180, 96.7%.
- The call ("it misses 7 out of 10 real failures") is the right one-sentence answer.
- Missing: that the 30% rests on only 20 failures. With so few, its 95% interval runs from about 15% to 52%.

## What the judge would report
**The question:** Two releases of 1,000 answers fail 10% (A) and 20% (B) of the time. What does the judge report for
each, what share of A's flags are real, and what follows from it?
**Solution**
Apply the catch rate to the real failures and the false-flag rate to the good answers only.

```python
caught_share = 6 / 20       # of real failures, flagged
false_flag_share = 6 / 180  # of good answers, flagged anyway
for release, true_rate in (("A", 0.10), ("B", 0.20)):
    failures = 1000 * true_rate
    good = 1000 - failures
    caught = caught_share * failures
    flagged = caught + false_flag_share * good
    print(f"{release}: reported {flagged / 1000:.1%},"
          f" real share of flags {caught / flagged:.0%}")
```

```result
A: reported 6.0%, real share of flags 50%
B: reported 8.7%, real share of flags 69%
```

**Why it's right**
A true gap of 10 points shows up as 2.7. The judge still ranks the releases correctly, so it can compare releases if
the same judge is used the same way and the gap is read against its noise. It is poor at finding failures to fix: it
finds 3 in 10, and half of what it flags in A is fine.

**What you did:** the setup right in shape; the false flags applied to all 1,000 answers.
- `fpr * 1000` should be `fpr * (1000 - real)`: only good answers can be false flags. That turns 6.0% into 6.3% and 8.7%
  into 9.3%, and A's precision from 50% into 47%.
- Writing the setup before the code, and reading the result ("it squeezes a 10-point gap into 3 points"), were the
  strong parts.
- The first run failed on a misspelled name (`flaged`). Fixed in one try, and it doesn't count against the score.

## What you do next
**The question:** What do you look at first and change, how do you check the change without fooling yourself, and
what bar must the judge clear?
**Solution**
Read the 14 misses and the 6 false flags for a pattern, then make the criterion more specific, judge one claim at a
time, add examples from the misses, and ask for the reason before the verdict. Test on held-out labels that are never
used for tuning, and size that set by its failures, because the catch rate rests on failures alone:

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

Find likely failures first and label extra of them if 1,000 labels is too many. Have both support leads label a share
of the same answers, to know their own agreement. Bar: catch at least 80% of failures and pass at least 90% of good
answers on the held-out set, with the low end of each interval above a stated floor.

**Why it's right**
A test set of 200 at a 10% failure rate has about 20 failures, the same thin base as the table that started the
question, so it can't show the fix worked to better than about ±18 points.

**What you did:** a good first look and a good bar; the test set is sized in answers, not failures.
- Reading the 14 misses first, a claim-by-claim prompt and a held-out set were all right.
- "200 new answers" holds about 20 failures. Say the number of failures the test needs, then the labels that takes.
- The one-line message to the team was clear and honest. Add the two rates to it.

## What to remember
- Agreement hides the rare class. Report the share of failures caught and the share of good answers passed, each over
  the humans' totals.
- Size a judge's test set by the number of failures in it, not by the number of answers.
- Only good answers can be false flags: multiply the false-flag rate by the good answers, not by all of them.
