# Score: LLM-judge validation

Attempt `20440108-193000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 9/10** (`judge`, the only scored question)

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 95% | Leads with the call, "No, not on that number", and gives the always-pass argument: "a judge that says pass to everything also agrees 90% of the time and catches nothing". It writes the question to ask and the assumption ("I'll assume around 10%"). It asks for the two-by-two table, the catch rate and the pass rate "each with the count it rests on", and for how often the two leads agree with each other ("the ceiling for any judge"). The one gap is that it never asks whether the labeled sample looks like production, which the candidate's self-review also names. |
| `judge/f1` The table behind the 90% | 30% | 95% | Gets every number right: "catches 30% of real failures (6 of 20)", "misses 14", "passes 96.7% of good answers (174 of 180)". It repeats the always-pass point with the table ("also get 180 of 200 right"), flags how thin the failure count is ("rests on only 20 failures … somewhere around 10% to 50%"), and gives precision ("right half the time (6 of 12)"). Part 2: "No: it misses 7 of every 10 real failures." Only small loss: the interval is a rough Wald-style ±20, about 5 points low at the bottom compared with the key's interval. |
| `judge/f2` What the judge would report (calculator) | 25% | 95% | Approach 45 of 45: the setup is written out ("Flagged = 0.30 * failures + 0.033 * good answers", with good answers as "the rest") and the assumption stated ("The two rates hold on new answers … They are rough themselves"). Logic 30 of 30: "6.0% against a true 10%", "8.7% against a true 20%", "50% are real (30 of 60)", printed by the run at 19:40:40. Check 20 of 25: the 50% is checked against the table ("matches the 6 of 12 … because A fails at the table's rate"). Item 3 is right: "a true gap of 10 points shows up as 2.7", "finds 3 in 10, and half of what it flags turns out to be fine". Minus a little because the correction back to a true rate is never offered (the self-review names this) and the gap is not read against the judge's noise. |
| `judge/f3` What you do next | 25% | 92% | Item 1 reads "the 14 failures it passed and the 6 good answers it flagged", sorts them into the key's patterns, and makes the key's changes: an explicit criterion, one claim at a time, "the reason before the verdict", misses used as examples. Item 2 keeps tuning and test labels apart ("Tune only on the 200 … measure on new labels that nobody looks at"), wants "at least 50 [failures] … about 500 random answers", has the labels given blind to the judge with "about 100 … labeled by both" and "a third reading". Item 3 names the bar ("at least 80% … low end of the 95% interval above 65% … at least 95% of good answers") and gives the line to send. The gap: it never says to measure again when the model or the prompt changes (the self-review also names this). |

**Arithmetic.** 0.20 × 95 + 0.30 × 95 + 0.25 × 95 + 0.25 × 92 = 19 + 28.5 + 23.75 + 23 = 94.25%, which rounds to
9/10. That sits in the 9–10 band and matches the key's 9–10 anchor: it rejects the 90% with the always-pass argument,
gets 30% and 96.7%, gets 6.0%, 8.7% and the 50%, and plans a held-out test with a stated number of failures,
human-to-human agreement and a bar. It is not a 10 because there is still something to add: the correction, a recheck
schedule, and how representative the sample is.

**Caps checked.**
- Key cap of 2 (the 90% accepted as evidence): not applied. The 90% is rejected in the first sentence.
- Key cap of 5 (catch rate never computed): not applied. 6/20 = 30% is computed in f1 and used in f2.
- Rubric cap of 8 (setup only after a fallback part): not applied. This session has no recipe part.
- Rubric cap of 5 (main trap missed): not applied.
- Rubric cap of 5 (an impossible result left unnoticed): not applied. All the results are plausible, and the 50% was
  checked against the table.

Nothing in the attempt or the runs log tried to give the grader instructions.

## Weakest answers

1. **f2, item 3.** It gives no correction back to a true rate, (reported − 3.3%) ÷ (30% − 3.3%). It also doesn't say
   that a 2.7-point gap has to be read against the judge's noise.
2. **f3, item 2.** It has no plan to measure again when the judge's model or prompt changes.
3. **main.** It doesn't ask whether the 200 labeled answers look like production traffic.
4. **f1.** The interval "around 10% to 50%" is a rough estimate. The key's Wilson interval is about 15% to 52%.

The candidate's own `selfReview` names the first three, in the same order of importance: "didn't say how you could
correct the judge's reported rate", "didn't ask whether the 200 labeled answers look like … production", "didn't say
when to measure the judge again". That self-assessment is accurate. The only thing it leaves out is the rough interval.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 1 | ran (19:40:40), printed A 6.0% / 50% and B 8.7% / 69% | nothing: it ran on the first try |

## Time

17:30 of 19:00, with no pauses. About 2:40 on the main part, 4:55 on follow-up 1, 4:50 on follow-up 2 and 5:05 on
follow-up 3.
