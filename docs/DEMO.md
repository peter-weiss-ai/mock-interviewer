# Demo

One practice session from start to finish: choosing it, answering a SQL question, and reading Claude Code's review,
then a chart of how far that grader can be trusted. The answer is the sample attempt that ships with the repository,
and the candidate, the company and every number in it are made up.

## 1. Pick a session

<img src="sessions.png" width="420" alt="The session list, grouped by track, with each session's parts, questions and minutes">

48 sessions in 9 tracks, from SQL drills to full one-hour loops. Each one says up front how many questions and parts
it has and how long it takes.

## 2. Answer it like a live round

![A SQL question: the tables on the left; the think-aloud boxes, the code box and its result on the right](interview.png)

The question and its tables on the left; on the right, three think-aloud boxes (approach, assumptions, how you'd check)
and a code box with no autocomplete. SQL runs read-only against practice data with planted traps, and each follow-up
appears only when you say you're done with the part in front of you.

## 3. Get graded against a written rubric

![The review: what you did and what went wrong, then the solution with its Run this result](review.png)

Claude Code grades the saved attempt afterwards against [the rubric](../rubric/SCORING.md) and the session's answer
key. The review shows your answer, what went wrong, the solution and why it's right; **Run this** re-runs the solution
against the same data.

## 4. Check the grader

![Grader score against reference score for two rounds of 75 gradings: green bubbles on the diagonal are the same score, gold ones 1 or 2 points apart](grader-agreement.svg)

An AI grader can be confidently wrong or inconsistent, so its scores are only worth having once you know how far to
trust them. In round 1, Claude Code graded 20 practice attempts with known mistakes 3 times each, against scores set
before any grading. It matched those scores 83% of the time and was never more than 1 point off. Round 2 added a
point-by-point scoring table to the rubric: part scores agreed more than twice as closely, but the same score fell to
77%, with almost half the misses at the top, where the new reference gave a 10 and the grader held a 9.
[eval/](../eval/README.md) explains why the study stopped at two rounds, and its limits.

## Run it yourself

```text
python3 build_data.py
python3 server.py --demo --port 8780
```

Open the address the server prints and choose **See a sample review**. Demo mode writes nothing to the repository.
