# Score: LLM-judge validation

Attempt `20440108-193000` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**judge: 9/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 92% | Leads with the call, "No, not on that number", and gives the always-pass argument: "a judge that says pass to everything also agrees 90% of the time and catches nothing". It writes the question to ask and the assumption ("I'll assume around 10%"), asks for "the two-by-two table" and both rates "each with the count it rests on", and names human-to-human agreement as "the ceiling for any judge". The one gap is that it never asks whether the labeled sample looks like production (the candidate's own note says the same). |
| `judge/f1` The table behind the 90% | 30% | 95% | Gets both rates right: "catches 30% of real failures (6 of 20)" and "passes 96.7% of good answers (174 of 180)". Shows the always-pass judge "would also get 180 of 200 right", flags the thin count ("rests on only 20 failures ... somewhere around 10% to 50%"; the reference Wilson interval is 15% to 52%, so the rough normal interval is a bit wide but makes the right point), and mentions precision ("right half the time (6 of 12)"). Part 2 is the key's line almost word for word: "No: it misses 7 of every 10 real failures." |
| `judge/f2` What the judge would report (calculator) | 25% | 94% | Approach, 42 of 45: the setup is written out ("Flagged = 0.30 * failures + 0.033 * good answers"), the false-flag rate is applied to the good answers only, and the assumption says the rates are "rough themselves, since the first rests on 20 failures". Logic, 30 of 30: "6.0% against a true 10%", "8.7% against a true 20%", "50% are real (30 of 60)", all from the single run at 19:40:40, which printed `A reported 6.0% ... real share of flags 50%`. Check, 22 of 25: the 50% is cross-checked against the table ("matches the 6 of 12 ... because A fails at the table's rate"). Interpretation: "a true gap of 10 points shows up as 2.7 ... direction at best ... finds 3 in 10, and half of what it flags turns out to be fine." The correction back to the true rate is not given. That earns extra credit when present and is not a deduction here. |
| `judge/f3` What you do next | 25% | 92% | Part 1 reads "the 14 failures it passed and the 6 good answers it flagged", sorts them into the key's patterns, and changes the judge: an explicit criterion, claims checked "one at a time", "the reason before the verdict", and the misses added as examples. Part 2 tunes on the 200 and tests on new held-out labels with a stated failure count ("at least 50, which at a 10% failure rate is about 500 random answers"). Labeling is blind to the judge, about 100 answers are double-labeled, and "a third reading settles their disagreements". Part 3 gives a named bar ("at least 80% ... low end of the 95% interval above 65% ... at least 95% of good answers ... close to how often one lead catches the other's failures") and the line to send with 6 of 20. The gap is that it never says when to re-measure, for example after a model or prompt change (the candidate's own note names this too). |

**Arithmetic.** 0.20 × 92 + 0.30 × 95 + 0.25 × 94 + 0.25 × 92 = 18.4 + 28.5 + 23.5 + 23.0 = 93.4%, which rounds to
9/10. That is in the 9–10 band and fits the key's 9–10 anchor: it rejects the 90% with the always-pass argument,
gives 30% and 96.7%, gives 6.0%, 8.7% and 50%, and has a held-out test with a stated number of failures,
human-to-human agreement and a bar. It is not a 10 because there is still something to add: whether the sample is
representative, the recheck cadence, and the correction formula.

**Caps checked.**
- Cap of 2 (the 90% accepted as evidence): not applied. The first sentence rejects it.
- Cap of 5 (catch rate never computed): not applied. 6 of 20 = 30% is computed in f1 and used in f2 and f3.
- Cap of 5 (main trap missed, SCORING.md): not applied, for the same reason.
- Cap of 5 (a coding part's result visibly wrong and unnoticed): not applied. The f2 run's output is correct.
- Cap of 8 (setup only after a fallback recipe): not applied. This session has no recipe part, and the f2 setup was
  in place at its `atReveal` snapshot (19:42:25) along with the run at 19:40:40.

Reveal order: every part's final text is the same as its `atReveal` snapshot, so nothing was added with a later part
in view. f3 was the last part and has no snapshot. Nothing in the attempt or the runs log asks the grader to do
anything.

All four reference blocks in the answer key were run through `server.run_python` and gave the outputs printed in
the key.

## Weakest answers

1. **f3, the recheck cadence.** The plan measures the fixed judge once on 500 new labels, but it never says that the
   judge has to be measured again when the assistant's model or the judge's prompt changes.
2. **Main, sample representativeness.** It never asks whether the 200 labeled answers look like production traffic.
3. **f2, the correction.** It doesn't show that the two rates can turn the reported rate back into an estimate of
   the true rate: (reported − 3.3%) ÷ (30% − 3.3%). It also doesn't add that this estimate is only as good as rates
   measured on 20 failures.
4. **f1, the interval.** "Around 10% to 50%" is a rough normal interval. The Wilson interval is 15% to 52%, so the
   point stands.

The candidate's `selfReview` lists the same three main gaps: the correction ("didn't say how you could correct the
judge's reported rate"), representativeness ("didn't ask whether the 200 labeled answers look like ... production")
and the recheck ("didn't say when to measure the judge again"). It is an accurate self-assessment. None of the three
costs much, because the core of every part landed.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 1 | ran at 19:40:40 and printed both releases | nothing: it ran first time |

## Time

17:30 of 19:00, with no pauses and no overtime. Main took about 2:40, f1 about 4:55, f2 about 4:50 and f3 about 5:05.
