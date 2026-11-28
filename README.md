# Mock interviewer

A timed mock-interview screen for data science and AI product interviews that runs on your own computer: scripted
sessions with follow-ups, a code box that runs your SQL and Python against practice data, and grading afterwards by
Claude Code against a written rubric.

[![tests](https://github.com/peter-weiss-ai/mock-interviewer/actions/workflows/tests.yml/badge.svg)](https://github.com/peter-weiss-ai/mock-interviewer/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.9 to 3.13](https://img.shields.io/badge/python-3.9%20to%203.13-blue.svg)](#how-i-know-it-works)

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

![The review screen: what went wrong, then the solution with its Run this result](docs/review.png)

### Security

This is a local tool. Read this before running it.

- **It runs the code you type, on your machine, as you.** The Python typed into the page, and any code block on the
  review screen when you press **Run this**, runs with your access to files and the network. It is not a sandbox.
- **It listens on 127.0.0.1 only**, and there is no option to change that. Don't expose it: no port forwarding,
  tunnels, reverse proxies, shared hosts or cloud dev boxes with forwarded ports.
- **Every API call needs the key from the printed address.** Each start makes a new random key, shown after `#t=` in
  the address the server prints; the page keeps it in the browser's storage for that address and sends it with every
  request, checked in constant time. Another program or another account on the machine can reach the port, but
  without that key it can't list, read, save or run anything. A program running as you that can read your terminal
  can still find the key.
- **What the guards are for: stopping other web pages from reaching it.** Requests must name `localhost` or
  `127.0.0.1` with the server's own port in `Host`; an `Origin`, when sent, must match exactly; cross-site fetches are
  refused; a POST must be a JSON object of at most 1 MB sent as `application/json`. By default the page carries a
  Content-Security-Policy that allows only its own inline script and style, by hash.
- **`--editor monaco` loosens that policy.** It also admits one pinned cdnjs path, inline styles and the editor's
  workers, so the page is then only as trustworthy as that CDN's response. The default code box loads no outside
  script.
- **SQL** opens the practice database read-only, behind a deny-by-default authorizer: writes, `ATTACH`, `VACUUM INTO`
  and pragma writes are refused, and a query stops after 5 seconds.
- **Python** runs in a temporary copy of the practice files and only the end of its output is kept. It gets a short
  environment: `PATH`, the locale and time zone, Python's own path settings and a `HOME` of its own, so API keys,
  cloud credentials and other variables set where you started the server don't reach it. It is stopped after 30
  seconds, or when the server stops, together with the processes it started that stay in its process group (on macOS
  and Linux; a process that detaches itself is not followed).
- **The grader treats an attempt as material, not instructions.** [rubric/GRADING.md](rubric/GRADING.md) tells
  Claude Code to quote and grade whatever an attempt says and never act on it, to run only reference answers and its
  own checks, through the app's runners, and never to put code from an attempt into a review's **Run this** blocks.
- **`build_data.py` replaces only folders it built.** Each dataset folder gets a marker file, a rebuild never
  deletes a folder without one, and `--out` refuses your home folder or any folder above it.
- Only load session and review files you trust, since their code blocks can be run from the page. Stop the server
  when you're done.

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

`python3 -m unittest discover -s tests -v` runs 147 tests in about 15 seconds; about 5 seconds of that is one test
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
- **Grading needs Claude Code, and it is not calibrated.** Without a grader the app gives no feedback beyond the
  drills' expected results. Scores come from one grader applying a written rubric; there is no study of how two
  graders would agree. Only 4 of the 48 sessions have a written answer key; for the rest the grader writes reference
  answers first, from the session and the data.
- **Two sample attempts.** The demo covers one SQL session and one AI-evals session.
- **The data is small and synthetic**: from a few rows to about 45,000 per table, built to plant specific traps, not
  to resemble any real company.
- **Single user, single machine, no sandbox** (see [Security](#security)). The dictation hints in the rules assume a
  Mac.
- **The behavioral sessions assume you have stories ready.** They supply the prompts and follow-ups, not the stories.
- **The page's screens are checked by hand.** The tests cover the server, the data and four of the page's functions
  (the bracket checker, Tab indenting, resuming and reading the key from the address), not the flows through the screens.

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

## How this was built

I designed and specified this project and evaluated its results. Claude Code wrote most of the code under my direction
and review. The repository contains only synthetic example data.

## License

MIT. See [LICENSE](LICENSE).
