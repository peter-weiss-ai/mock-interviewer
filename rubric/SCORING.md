# Scoring rubric

Every scored question gets one whole number from 1 to 10. This file says what the numbers mean and how to get from a
saved attempt to one. [GRADING.md](GRADING.md) says who does the grading, what they read and what they write.

The answer key for a session (in [`grader_notes/`](../grader_notes/), where one exists) adds the session's own
part weights, reference answers, wrong answers and caps. Where the key and this file differ, the key wins for that
session.

## The bands

| Score | What it means |
|---|---|
| 9–10 | Would pass a senior interview loop as written. A 10 leaves nothing to add. |
| 7–8 | The right approach and a clear answer, with one real gap. |
| 5–6 | The right shape, but it misses one main trap, or one part never lands. |
| 3–4 | Some parts are right, but it misses the main traps, or several parts don't land. |
| 1–2 | Would not pass: the wrong approach throughout, or mostly blank. |

## Step 1: score each part as a percentage

**Coding parts (SQL and Python) are graded on intent, not on whether the code runs.**

| Share | What earns it |
|---|---|
| 45% | **Approach and assumptions.** Which construct or method, and why. What is assumed about nulls, duplicates, ties, the denominator and the time window. An assumption counts only when it is written down, in the Think out loud boxes or in a comment. A case handled in code without a word earns the logic share, not this one. |
| 30% | **The logic as meant.** If someone fixed only the syntax, would it give the right answer? |
| 25% | **The check.** How the candidate would know the result is right: a row count that must match, a total that must add up, one case traced by hand. A check that was run and read counts more than one that was only named. |
| 0% | **Syntax, and whether it ran.** Pseudo-code, a half-remembered function and a described step ("then keep the first row per customer") all count as written correctly. So does correct syntax from another SQL dialect, even where SQLite rejects it. |

Code that never ran but names the traps scores above code that runs and is wrong without the candidate noticing.

**Calculator parts** (a Python box used for arithmetic in a statistics, case or evals question) are graded on the
setup written above the code: what multiplies what, which standard error, what the number means, and the call it
leads to. The code itself earns nothing, and a right number with no setup earns the logic share only.

**Spoken parts** are graded on the answer key's criteria for that part. Across all of them, credit goes to an answer
that leads with the call or the number, commits to one choice and says why, puts a number, a formula or a time
window where the part asks for one, uses the numbers on the screen, and says what would change the candidate's mind.
Length, confidence and vocabulary earn nothing by themselves.

**A follow-up can recover an earlier gap.** If a follow-up answer states an assumption the coding part left out,
credit it in the coding part and say in the score file that it took the prompt.

## Step 2: combine the parts into a question score

1. **Weight the parts** with the answer key's weights. Without a key, coding parts carry 75 to 80% of a question
   between them and the follow-ups the rest; a question with only spoken parts weights them equally.
2. **Divide the weighted percentage by 10 and round** to the nearest whole number (halves round up): 73.1% is 7/10.
   The minimum is 1.
3. **Check the number against the bands.** If the evidence plainly fits another band, move the score to the nearest
   edge of the band the evidence fits, and say why in the score file.
4. **Apply the caps last.**

## Step 3: apply the caps

A cap is a maximum for the question. It never raises a score.

| Cap | When |
|---|---|
| 8 | The setup came only after a fallback part (a "recipe in words") was shown. Use the attempt's reveal times: numbers written before the recipe appeared are credited as unaided. |
| 5 | The answer key's main trap for the question is missed and the candidate never notices it, in the part or in a follow-up. |
| 5 | A coding part returns a result the candidate could have seen was wrong (more rows than entities, a rate over 100%) and nothing in the attempt says so. |
| 2 | The answer accepts the headline claim the question is built to question (for example "90% agreement, so the judge is fine") and the rest builds on it. |

An answer key can add caps of its own, written the same way ("capped at 5 if ...").

## Step 4: sessions with several scored questions

Each scored question gets its own score. The session's score is their average, to one decimal. A warm-up or a drill
marked `unscored` in the session file gets no number: the two drill sessions get a check file instead (see
[GRADING.md](GRADING.md)).

## How far from running (outside the score)

For each coding part, the score file also records how close the code was to running: ran on the first try, ran after
N tries, never ran, or not attempted, and what stood in the way (clause order, a join with no `ON`, a pandas method
name, date parsing). This is kept apart from the score on purpose. It says how much syntax practice is needed before
a live round, where code is expected to run, and it never moves the number.

## Worked example

A SQL question with two coding parts (37.5% each) and a spoken follow-up (25%):

| Part | Approach and assumptions (45%) | Logic (30%) | Check (25%) | Part score |
|---|---|---|---|---|
| Part 1 | 35 of 45 | 30 of 30 | 15 of 25 | 80% |
| Part 2 | 25 of 45 | 25 of 30 | 15 of 25 | 65% |
| Follow-up | spoken criteria | | | 75% |

0.375 × 80 + 0.375 × 65 + 0.25 × 75 = 73.1%, so 7/10. That fits the 7–8 band (the right approach, one real gap) and no
cap applies. This is the arithmetic behind the sample score file in
[`demo/sql-dedup-latest-record.score.md`](../demo/sql-dedup-latest-record.score.md).
