# Demo

A one-minute tour of the app, using the sample attempt that ships with the repository. The candidate, the company and
every number are made up.

## 1. Pick a session

![The session list, grouped by track, with each session's parts, questions and minutes](sessions.png)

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

![Grader score against reference score for two rounds of 75 gradings: most bubbles on the diagonal](grader-agreement.svg)

The grader was measured against reference scores set before grading, in two rounds: 83%, then 77%, the same score,
and 148 of 150 gradings within 1 point. Round 2's misses cluster at the top, where the new reference gave a 10 and the
grader held a 9. The method and limits are in [eval/](../eval/README.md).

## Run it yourself

```text
python3 build_data.py
python3 server.py --demo --port 8780
```

Open the address the server prints and choose **See a sample review**. Demo mode writes nothing to the repository.
