# Sample attempts

Everything in this folder is made up. It shows what one graded attempt looks like from end to end, for two
sessions, without anyone having to take them first. The candidate is invented, and so are the answers, the times
and the mistakes; the mistakes are the common ones listed in each session's answer key.

| Session | Kind | Score |
|---|---|---|
| `sql-dedup-latest-record` | two SQL parts and a spoken follow-up | 7/10 |
| `evals-judge-validation` | three spoken parts and one calculator part | 7/10 |

For each session there are four files:

| File | What it is | Read by |
|---|---|---|
| `<id>.attempt.json` | the saved attempt, in exactly the shape the server writes | the review screen |
| `<id>.runs.jsonl` | every run of the code during the attempt, as the server logs it | the grader |
| `<id>.score.md` | the score file the grader writes: one line per part, the arithmetic, the caps | people |
| `<id>.review.md` | the review the review screen shows next to the answers | the review screen |

To see them on the review screen, build the data once, start the server in demo mode and open the whole address it
prints:

```text
python3 build_data.py
python3 server.py --demo --port 8780
```

Then choose **See a sample review** on either session. Demo mode never writes to this folder: anything you type in a
session goes to a temporary folder that is removed when the server stops.

The code in the runs logs was run for real against the built data, and every query and script in the two reviews is
run again by `tests/test_reference_answers.py`, which compares the output with the result printed under it.
