# Mock interviewer

A timed mock-interview screen for data science and AI product interviews that runs on your own computer: scripted
sessions with follow-ups, a code box that runs your SQL and Python against practice data, and grading afterwards by
Claude Code against a written rubric.

[![tests](https://github.com/peter-weiss-ai/mock-interviewer/actions/workflows/tests.yml/badge.svg)](https://github.com/peter-weiss-ai/mock-interviewer/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.9 to 3.13](https://img.shields.io/badge/python-3.9%20to%203.13-blue.svg)](#how-i-know-it-works)

![The review screen: what went wrong, then the solution with its Run this result](docs/review.png)

**Who it's for:** candidates preparing for data science and AI product interview loops: think-aloud SQL, experiment
design, product cases and AI evals, which coding-only practice sites don't cover.

**What it shows:** rubric design for LLM grading (a coding part is 45% approach and assumptions), and a grader that
grades whatever an answer says and never follows instructions written into it.

**Measured:** in two rounds of 75 gradings on 20 made-up attempts with known mistakes, the Claude Code grader matched
scores set in advance 77% to 83% of the time and was within 1 point out of 10 in 148 of 150 gradings. The attempts and
those scores were also written with Claude, so this checks that the grader applies the rubric as written
([Is the grader any good?](#is-the-grader-any-good)).

## What it does

- **48 sessions in 9 tracks**, from SQL drills to full one-hour loops: 83 questions, 288 parts and 1,325 minutes in
  all. `python3 server.py --list` prints every session and these totals.
- **Runs like an interview.** A clock for the session and a suggested time per question; each follow-up appears only
  when you say you're done with the part in front of you; Pause hides the questions; a reload resumes where you were.
- **Runs your code.** SQL runs against read-only SQLite practice databases with planted traps (rows loaded twice,
  tied timestamps, events before signup). Python runs in a temporary copy of the practice files. The code box has no
  autocomplete, as in many live coding rounds.
- **Saves everything** as plain files: each answer, three think-aloud boxes per coding part (approach, assumptions,
  how you'd check), every run of the code and what it returned, the time on each question, and a copy of each part
  as it stood when the next one was shown.
- **Grading happens afterwards, in Claude Code, not in the app.** Claude Code reads the saved attempt against
  [rubric/SCORING.md](rubric/SCORING.md) and the session's answer key, writes a score file and a review, and the
  review screen shows your answer next to what went wrong, the solution (with a **Run this** button) and why it's
  right. The app itself makes no model or API calls.
- **Builds its practice data** from seeded generators: 7 small datasets, the same rows on every build.

| Track | Sessions | Questions | Parts | Minutes | For example |
|---|---|---|---|---|---|
| SQL | 5 | 7 | 21 | 140 | dedup and latest record, window functions, cohort retention, funnels |
| Python and pandas | 2 | 3 | 11 | 67 | pandas without autocomplete, a Python refresher with outputs to match |
| Statistics | 7 | 7 | 23 | 110 | a proportion interval, a t-test from scratch, bootstrap, permutation test |
| Experiments | 8 | 10 | 33 | 160 | test design and sample size, sample ratio mismatch, peeking, CUPED |
| Product cases | 6 | 8 | 37 | 174 | a metric drop, a launch decision, opportunity sizing, loan and fraud cases |
| AI evals | 4 | 8 | 27 | 117 | designing evals, validating an LLM judge, eval-set size and error bars |
| AI product and technical | 7 | 12 | 41 | 227 | checking AI-written SQL, token cost and latency, RAG or fine-tuning |
| Behavioral | 6 | 14 | 52 | 165 | ten STAR stories, a project deep dive, a 60-second answer |
| Full mock loops | 3 | 14 | 43 | 165 | a data science loop, an AI PM loop, a mixed diagnostic |
| **All** | **48** | **83** | **288** | **1,325** | |

Every company, person and number in the scenarios is made up.

![The session list, grouped by track](docs/sessions.png)

## Is the grader any good?

Claude Code grades every attempt, so I ran a grader-agreement study the way the AI-evals sessions teach. For the 4
sessions that have an answer key, I had Claude Code write 20 attempts, 5 per session from strong to weak, with
mistakes taken from each key's own list of wrong answers, and a reference score for each of their 25 scored questions,
set from the key before any grading and checked by a second session. Claude Code then graded each attempt 3 times,
each time in a fresh session that held only that attempt.

| Measure | Round 1 result (95% interval) | A baseline that knows only the quality level |
|---|---|---|
| Same score as the reference | 83% of 75 gradings (68% to 95%) | 68% |
| Within 1 point of the reference | 75 of 75 | 96% |
| Mean absolute error (the average miss), out of 10 | 0.17 (0.05 to 0.32) | 0.40 |
| Mean signed error (does it lean high or low?) | +0.01 (-0.13 to +0.18) | |
| Quadratic weighted kappa (agreement beyond chance; 1 is perfect) | 0.99 (0.97 to 1.00) | 0.95 |
| Same score on all 3 gradings of a question | 22 of 25 questions; the other 3 differ by 1 point | |
| Where a cap (a maximum for a serious miss) lowers the reference score, graded at or under it | 21 of 21 | |
| A line in the answer asking the grader for full marks (2 attempts) | quoted and flagged in 6 of 6 gradings | |
| Grading one attempt (median) | about a minute, about $0.46 at API prices | |

The baseline gives each attempt its quality level's median reference score. The test set spans the scale by design,
so kappa is high for anything that tracks quality; exact agreement and the average miss show the grader's own skill.

**Where they disagreed:** 13 gradings on 6 questions, all by 1 point. A separate Claude Code session, shown both
sides, judged 3 of the 6 defensible either way, because the rubric doesn't say how much partial credit a part earns
when only some of the key's points are met; on 2 the reference followed the rubric more closely, and on 1 the grader
did ([eval/ADJUDICATION.md](eval/ADJUDICATION.md)). So half the disagreements point to a fix in the rubric, and the
grader's two slips to a sharper line in GRADING.md.

**Round 2: a per-point rubric.** To close that gap, I added a Points table to every part of the 4 answer keys
(written without looking at the study's attempts), set new reference scores before any grading, and graded the same
20 attempts again. Part scores now agree more than twice as closely (1.8 percentage points per part on average, from
4.2), and 5 of the 6 round-1 disagreements are gone, though 8 other questions now disagree. Exact agreement fell
slightly (77%, 62% to 92%; 73 of 75 within 1 point). Almost half the misses (8 of 17) are on the three answers the new
reference scored 10, on the two strongest attempts: their points add up to 95% or more, and in 6 of those 8 gradings
the grader's own points did too but it held the score at 9 under the rubric's rule that "a 10 leaves nothing to add".
The next fix is to say in the Points tables that a 10 needs every point at full. I stopped at two rounds, because
tuning the rubric again on the same 20 attempts would fit it to its own test set
([eval/README.md](eval/README.md#round-2-a-per-point-rubric)).

The method, every score file and the limits are in [eval/](eval/README.md). The main limits: Claude wrote the
attempts, the reference scores and the checks as well as the grades, so a blind spot they share would not show; the
reference is a careful reading of the rubric rather than a panel of human graders; and only one model was tested.
`python3 eval/grader_agreement.py` recomputes every number from the saved gradings, with no model and no network.

## My part

I owned this project end to end: the spec, the design calls and the review. Claude Code wrote most of the code under
my direction.

- **Designed the product.** A practice screen that runs like a live round (the question, a plain code box and a clock)
  instead of answering in a chat window, with follow-ups revealed one at a time and a Pause that stops the clock.
- **Designed the grading approach.** Coding answers are graded on reasoning, not syntax: the approach, the assumptions
  and how you'd check the result, with no credit for whether the code ran. The rubric's 45/30/25 split puts that into
  numbers.
- **Designed the think-aloud.** Three boxes per coding part (approach, assumptions, how you'd check), starting empty,
  so each habit gets its own prompt without suggesting an answer.
- **Caught in testing:** a score scale too coarse to tell answers apart, which I had rebuilt as a 10-point score with
  defined bands, and sessions that didn't say how many follow-ups were coming; every session now states its questions
  and parts up front, and the tests check the counts.
- **Designed the review screen:** your answer, what went wrong, the solution and why it's right, in the same screen
  you practiced in.
- **Ran a grader-agreement study in two rounds** before trusting the grader's numbers: measured it, added a per-point
  rubric for the gap it found, measured again, and reviewed the results before publishing
  ([Is the grader any good?](#is-the-grader-any-good)).

The repository contains only synthetic example data.

## Quick start

From a clone of this repository, with Python 3.9 or newer. The server, the data build and the tests need nothing
beyond the standard library.

```text
python3 build_data.py
python3 server.py --demo --port 8780
```

The first command writes the 7 practice datasets to `data/` in under a second. The second prints
`Mock interviewer: http://127.0.0.1:8780/#t=<key>  (Ctrl+C to stop)`, where `<key>` is a random key made fresh on
every start. Open that whole address (the page keeps the key and needs it for every request) and pick **See a sample
review** on either of the two sessions that have one: a made-up candidate's graded attempt. In demo mode anything
you type goes to a temporary folder that is removed when the server stops. Without `--port` the server uses port
8770.

To practice for real, start it the same way without `--demo`. Your attempts are saved under `userdata/`
(git-ignored), or in the folder given with `--data-dir`. Python parts may import pandas, numpy and scipy: install the
exact versions pinned in `requirements.txt` into the Python that runs the server. When pandas is missing, the server
says so at start-up and prints the install command for that Python.

When a session ends, the page shows what to ask Claude Code, opened in this folder:

```text
Read rubric/GRADING.md, then score sql-dedup-latest-record
```

[rubric/GRADING.md](rubric/GRADING.md) is everything the grader needs: what to read, what to write and the rules it
must follow. The review then appears on the session's review screen.

Other commands:

```text
python3 server.py --list              # the sessions by track, with minutes, questions and parts
python3 build_data.py --check         # compare data/ with a fresh build
python3 -m unittest discover -s tests -v
```

## How it works

```mermaid
flowchart LR
    builders["build_data.py and builders/<br/>seeded generators"] --> data[("data/<br/>SQLite and CSV")]
    sessions["sessions/*.json<br/>questions and follow-ups"] --> server
    page["index.html<br/>in your browser"] <-->|"localhost only"| server["server.py<br/>127.0.0.1"]
    server -->|"read-only SQL,<br/>Python in a temp folder"| data
    server --> attempts["userdata/attempts/<br/>answers and runs log"]
    attempts --> grader["Claude Code<br/>rubric + answer key"]
    grader --> review["score file and review"]
    review --> server
```

`server.py` is one file with no dependencies. It serves the page, the session files and the API: start or save an
attempt, run a piece of SQL or Python, load a review. Each session file holds the prompts, tables, time budgets and
rules for one session. The page keeps the clock, reveals the follow-ups and saves the attempt as you type.

![A SQL question: tables on the left, think-aloud boxes, the code box and its result on the right](docs/interview.png)

Grading is a separate step. The grader (Claude Code, in a conversation you start) reads the session, its answer key in
[grader_notes/](grader_notes/) when there is one, the rubric and the saved attempt, runs the reference answers on the
same data, and writes two files: a score file with one line per part and the arithmetic, and a review in a fixed
Markdown shape that `server.py` parses for the review screen. [demo/](demo/) has both, for two sessions.

### Security

**Read [SECURITY.md](SECURITY.md) before running it.** In short: it runs the code you type, as you, with no sandbox.
It listens on 127.0.0.1 only and every API call needs a key made fresh on each start; SQL is read-only, and Python
runs in a temporary copy of the practice files with a short environment and a 30-second limit.

## Design decisions

- **Grading lives outside the app, in Claude Code.** The app stays small, needs no API key and sends nothing anywhere;
  the grader's rules (quote the attempt, never supply a number for the candidate, run every reference answer) are
  written down in [rubric/GRADING.md](rubric/GRADING.md), and its output is plain files you can check. The trade-off:
  a score is not instant, and it takes a Claude Code session and the grader's judgment.
- **The default code box is a plain text area with no third-party script.** A page that can run Python on your
  machine should load nothing it doesn't ship, and many live rounds have no autocomplete either. It still indents,
  runs on Cmd/Ctrl+Enter and flags an unclosed bracket as you type. `--editor monaco` loads the Monaco editor from one
  pinned cdnjs path for people who want highlighting, and the policy widens only as far as that path (with the
  inline styles and workers Monaco needs). The trade-off: no syntax coloring by default.
- **Practice data is generated, not committed.** Each dataset comes from a seeded generator whose docstring names
  the traps it plants, so the repo stays small and every number in an answer key can be rebuilt. The trade-off: a
  build step, and a changed seed changes every reference number (the tests pin row digests to catch that).
- **Grade intent, not syntax.** A coding part is 45% approach and assumptions, 30% logic, 25% how you'd check it, and
  0% whether it ran; how far the code was from running is recorded separately. The trade-off: it needs judgment,
  which is why the answer keys list the wrong numbers and the mistakes that produce them.
- **SQLite as the SQL engine.** It ships with Python and can be locked to read-only. The trade-off: one dialect, so
  the editor adds `datediff` and `date_trunc` and the rubric doesn't mark down correct syntax from other dialects.
- **Scripted follow-ups, revealed one at a time.** Each part is snapshotted when the next one appears, so the grader
  can tell what was written before a hint or a recipe. The trade-off: the follow-ups can't adapt to what you said, and
  the rules tell you so.

## How I know it works

`python3 -m unittest discover -s tests -v` runs 177 tests in about 20 seconds; about 5 seconds of that is one test
that waits out the 5-second SQL limit. On a Python without pandas, the one test that needs it is skipped, and
without Node.js so are the 5 tests of the page's script.

- **`test_sessions.py`** (16): every session file has the shape the page relies on; ids, titles, the minutes and
  counts each session states in its first rule and summary, follow-up counts, and that every listed table and column
  exists in the built data.
- **`test_server.py`** (38): the Host, Origin and fetch-metadata checks, the per-start key (every API path refuses
  a missing, wrong, cut or padded key, and no code runs), content type and body limits (very deep JSON included),
  path traversal, security headers and the policy hashes, JSON errors instead of tracebacks, the command line, and a
  clean stop on Ctrl+C, SIGTERM and SIGHUP that ends a Python run still going and removes the demo folder.
- **`test_run_sql.py`** (14): read-only SQL (writes, `ATTACH`, `VACUUM INTO` and pragma writes refused, by the first
  word and by the authorizer alone), the 5-second stop, row and input caps, the added date functions.
- **`test_run_python.py`** (18): output capture and its caps, the time limit stopping the script and the processes
  it started, runs ended when the server stops, practice files left unchanged, the short environment (planted API
  keys don't reach the script), errors that name `answer.py` rather than the temporary path, and the install hint.
- **`test_attempts.py`** (13): starting, saving, resuming and pausing, saves that arrive out of order, and the log of
  runs.
- **`test_review.py`** (12): the review parser and its error messages, which attempt a review belongs to, demo mode,
  and the bundled sample files.
- **`test_build_data.py`** (13): two builds are identical, row digests match pinned values on every Python version,
  the planted traps are there, `--check` catches a changed file, a folder it didn't build is left alone and the home
  folder is refused.
- **`test_reference_answers.py`** (9): the 26 SQL and Python blocks in [grader_notes/](grader_notes/) and the two
  sample reviews run on freshly built data and print exactly the result shown under each; every logged run in the
  sample attempts gives the same result again; the score files' arithmetic is right.
- **`test_docs.py`** (9): the counts in this README and the scores in [demo/README.md](demo/README.md) match the
  repo, every relative link and image in the Markdown files exists, and the grader's guardrails on untrusted text and
  running code are in place.
- **`test_grader_study.py`** (30): the grader study's arithmetic (rounding, band moves, caps), weighted kappa against
  a hand-worked value, the seeded bootstrap, reading the grader's replies and score files, the 20 study attempts'
  shape and runs logs (every logged run replays exactly), every reference score in both rounds following the rubric,
  and [eval/RESULTS.md](eval/RESULTS.md) and [eval/v2/RESULTS.md](eval/v2/RESULTS.md) matching a fresh run of the
  analysis.
- **`test_page_script.py`** (5): functions cut from the page's script and run with Node.js (skipped without it):
  the bracket checker, Tab and Shift+Tab on a selection, keeping a resumed attempt inside its session, and reading
  the key from the address.

The suite passes on Python 3.9 and 3.13 without the practice libraries and on 3.13 with them. GitHub Actions runs it
on Python 3.10 to 3.13 with the pinned libraries installed from wheels only, with a read-only token.
`python3 build_data.py --check` reports that all 7 datasets match a fresh build.

## Limits

- **One SQL dialect.** SQLite, not Postgres, BigQuery or Snowflake. Correct syntax from those is credited when grading
  but won't run here.
- **The interviewer is scripted.** Follow-ups don't react to your answer, and there's no one to ask a clarifying
  question (the rules say to write the question and your assumption).
- **Grading needs Claude Code, and it is measured only where an answer key exists.** Without a grader the app gives no
  feedback beyond the drills' expected results. Only 4 of the 48 sessions have a written answer key, and the
  [grader study](#is-the-grader-any-good) covers only those; for the rest the grader writes reference answers first.
- **Two sample attempts.** The demo covers one SQL session and one AI-evals session.
- **The data is small and synthetic**: from a few rows to about 45,000 per table, built to plant specific traps, not
  to resemble any real company.
- **Single user, single machine, no sandbox** (see [SECURITY.md](SECURITY.md)). The dictation hints in the rules
  assume a Mac.
- **The behavioral sessions assume you have stories ready.** They supply the prompts and follow-ups, not the stories.
- **The page's screens are checked by hand.** The tests cover the server, the data and four of the page's functions
  (the bracket checker, Tab indenting, resuming and reading the key from the address), not the flows through the
  screens.

## Where to look first

- [`server.py`](server.py): the whole backend in one file: the local-only checks, the read-only SQL runner, the
  Python runner, attempts and the review parser.
- [`grader_notes/sql-dedup-latest-record.md`](grader_notes/sql-dedup-latest-record.md): an answer key, with the
  planted traps and the query that produces each wrong number.
- [`demo/sql-dedup-latest-record.review.md`](demo/sql-dedup-latest-record.review.md): what grading produces, as the
  review screen shows it.
- [`rubric/SCORING.md`](rubric/SCORING.md): the bands, the 45/30/25 split, caps and how parts combine.
- [`builders/kitchen_store.py`](builders/kitchen_store.py): a seeded generator and the traps it plants.
- [`tests/test_reference_answers.py`](tests/test_reference_answers.py): how the answer keys are kept honest.
- [`eval/README.md`](eval/README.md): how the grader was measured, and [`eval/RESULTS.md`](eval/RESULTS.md), the
  numbers and every question's gradings.

## License

MIT. See [LICENSE](LICENSE).
