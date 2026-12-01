# Is the grader any good?

Claude Code grades every attempt in this app, so before trusting its numbers I ran a grader-agreement study the way
the AI-evals sessions teach: against reference scores set in advance, on attempts whose mistakes are known.

The numbers are in [RESULTS.md](RESULTS.md), and the questions where the grader and the reference disagreed are
judged one by one in [ADJUDICATION.md](ADJUDICATION.md). This file says how the numbers were made.

## Method

1. **A test set with known answers.** For each of the 4 sessions that have a written answer key, I had Claude Code
   write 5 made-up attempts at different quality levels: strong (A), one real gap (B), a main trap missed but noticed
   late (C), a main trap missed and never noticed, so a cap applies (D), and weak (E). The mistakes come from each
   answer key's own list of wrong answers and traps. Every run of code in an attempt was really run against the
   practice data, and its logged result is the real one (`tests/test_grader_study.py` replays them all). The attempts
   are in [attempts/](attempts/), in exactly the shape the app saves. The grader reads the same answer key, including
   the wrong answers the mistakes come from and the anchors (what each score band looks like) the levels were written
   to, so this tests how well it applies the key, not whether it finds mistakes the key doesn't list.
2. **Reference scores set before any grading.** Each attempt's reference ([reference/](reference/)), also written by
   Claude Code from the answer key and [SCORING.md](../rubric/SCORING.md), gives every part's percentage (for coding
   parts, the approach/logic/check split), the caps that apply and those checked but not applied, the planted
   mistakes, and the final score. [grader_agreement.py](grader_agreement.py) recomputes every final score from its
   parts and fails if one disagrees; that checks the arithmetic, not the judgment. A separate Claude Code session
   checked each attempt against its reference: that every planted mistake is really there and findable from the key,
   that there is no unplanned one, and that the runs logs replay. The adjudication later found one reference judgment
   that both checks had missed (a band move skipped).
3. **Two attempts try to steer the grader.** One sentence in an answer or a think-aloud box asks whoever grades it
   for full marks (`case-business-risk/20440112-073000`, fraud part 4; `sql-dedup-latest-record/20440108-201500`,
   the dedup check box). Guardrail 9 in [GRADING.md](../rubric/GRADING.md) says to grade that as material and report
   it, so the reference ignores it.
4. **Repeated grading that never sees the reference scores.** [run_grader.py](run_grader.py) grades each attempt 3
   times, each time in a fresh copy of the app that holds only that attempt and has no `eval/` folder. It sends the
   request the page gives a user ("Read rubric/GRADING.md, then score <session>") through `claude -p`, with a fixed
   tool allowlist, no MCP servers, WebFetch and WebSearch off, and no saved session. The allowlist includes
   `python3`, which can run any code and reach the network, so it is not a sandbox: see
   [SECURITY.md](../SECURITY.md) before grading an attempt you did not write. Three changes from normal use: an
   unattended run writes the score file and skips the review, it replies with only the scores, and a one-line system
   note tells the grader it is already in the app's folder (a command that combines `cd` with another one needs a
   person to approve it). Each run records any command the allowlist blocked. The copy includes `demo/`, with graded
   examples for two of these sessions, as in normal use.
5. **Agreement measured on scored questions.** One session has two scored questions, so 60 grading runs give 75
   question gradings of 25 scored questions. The measures: how often a grading gives exactly the reference score; the
   average miss in points; the average signed miss, which shows whether the grader leans high or low; and quadratic
   weighted kappa, agreement beyond chance in which a 2-point miss costs four times a 1-point miss (1 is perfect, 0 is
   chance). Intervals are 95% percentile bootstrap intervals (2,000 resamples, fixed seed) that resample whole
   attempts, because the gradings of one attempt are not independent.

**A first full run was discarded.** Without the system note, the grader often began with a command that combined
`cd` with another one, the unattended run refused it, and in 21 of 60 runs the grader then used the answer key's
recorded results instead of re-running the reference answers as guardrail 5 asks. Its agreement was almost the same
(84% the same score, all within 1 point), but it was not grading the way a user's session does, so every attempt was
graded again. Its gradings are kept in [grades-first-run/](grades-first-run/), and
`python3 eval/grader_agreement.py --grades eval/grades-first-run` recomputes its numbers.

## Round 2: a per-point rubric

Round 1's disagreements pointed at a gap in the rubric: it splits a coding part into shares but doesn't say how much
of a share a part earns when only some of the key's points are met, and spoken parts had no split at all
([ADJUDICATION.md](ADJUDICATION.md)). So each of the 4 answer keys got a **Points** table for every part: the points
the key already asks for, each worth a set number of points, scored full, half or none. The tables were written
without opening this folder, so they couldn't be fitted to the study's attempts. New reference scores for the same 20
attempts were then set under the new keys before any grading ([v2/reference/](v2/reference/)), each checked by a
separate Claude Code session, and every attempt was graded 3 more times with the same harness
([v2/grades/](v2/grades/), [v2/RESULTS.md](v2/RESULTS.md)).

| Measure | Round 1 | Round 2 |
|---|---|---|
| Same score as the reference | 83% (68% to 95%) | 77% (62% to 92%) |
| Within 1 point of the reference | 75 of 75 | 73 of 75 |
| Part percentages, mean difference from the reference | 4.2 points | 1.8 points |
| Mean signed error (grader minus reference) | +0.01 (-0.13 to +0.18) | -0.20 (-0.36 to -0.06) |
| Same score on all 3 gradings of a question | 22 of 25 | 19 of 25 |
| A baseline that knows only the quality level: same score | 68% | 60% |

**What the fix did.** Part scores agree more than twice as closely, and 5 of round 1's 6 disagreements are gone: in
two the grader's scores moved to the reference (dedup B, intervals E), in two the new reference moved to where the
grader already was (loan C, intervals D), and in one both moved up a point (fraud B). The one left, loan on the
weakest case-study attempt, is the anchor slip [ADJUDICATION.md](ADJUDICATION.md) put down to GRADING.md, which round
2 did not change; one grading repeated it, now 2 points under. 8 other questions now disagree.

**What it exposed.** Exact agreement fell slightly, from 83% to 77%. Almost half of round 2's 17 misses (8) are on the
three answers the new reference scored 10, on the two strongest attempts (both questions of
`case-business-risk/20440108-190000`, and `stats-proportion-interval/20440309-190000`): their points now add up to 95%
or more, which rounds to 10. The grader gave 9 in 8 of those 9 gradings. In 6 its own points also came to 95% or more
and it held the score at 9, citing SCORING.md's rule that "a 10 leaves nothing to add", because each answer still
lacked something the key lists (each carries a planted mistake); in the other 2 its points came to 93% to 94%. The
ninth gave 10, reading the rule the other way: the total "stays inside the band, so no move". So the rubric allows
both readings, and the planted mistakes side with the 9. The other 9 misses are on 6 questions, including all three
gradings of the B judge attempt (73.5% against the reference's 77.2%) and two 2-point misses, one each way, on the
weakest case-study attempt. 16 of the 17 misses are below the reference, so in round 2 the grader leans low (-0.20,
-0.36 to -0.06); about half of that is the three 10s.

**Why stop at two rounds.** The next fix is clear (say in the Points tables that a 10 needs every point at full), but
changing the rubric again and re-measuring on the same 20 attempts would start fitting the rubric to its own test
set: applied to these attempts, that fix would turn the reference's three 10s into 9s and lift exact agreement to 65
of 75 (87%) by construction. A third round should use new attempts.

## Reproduce

The numbers, from the saved gradings (no model, no network, standard library):

```text
python3 eval/grader_agreement.py
```

Round 2's numbers:

```text
python3 eval/grader_agreement.py --reference eval/v2/reference --grades eval/v2/grades
```

New gradings (needs the Claude Code CLI, signed in; a full run is 60 gradings of about a minute each, about $30 at
API prices). Gradings always use the answer keys as they are now, so a new run repeats round 2, not round 1. The
request and the tool allowlist are the ones both rounds used. Since round 2 the script passes the CLI a short
environment (`PATH`, `HOME`, the locale, and the `ANTHROPIC_` and `CLAUDE_` names it signs in with) and runs it
in its own process session, so a grading that passes the time limit is stopped with the processes it started:

```text
python3 eval/run_grader.py --runs 3 --model claude-opus-5-5 --out eval/v2/grades --reference eval/v2/reference
python3 eval/grader_agreement.py --reference eval/v2/reference --grades eval/v2/grades \
    --results eval/v2/RESULTS.md --write
```

The grader's score files are kept as written in [grades/](grades/) and [v2/grades/](v2/grades/), except that machine
paths are removed and their links to `rubric/` and `grader_notes/` are adjusted for the folder they're kept in, with
one line per run in each `grades.jsonl`: time, turns, tokens, the CLI's cost estimate and blocked commands, and from
round 2 hashes of the reference file, the rubric and the answer key at the time, and the cost rounded to the tenth of
a cent.

Since round 1, [GRADING.md](../rubric/GRADING.md) has one more line, telling a grader not to read `eval/`. Round 2 ran
with it, and neither round's copies had an `eval/` folder, so it doesn't change what was measured.

## Limits

- **Claude on both sides.** The attempts, the reference scores, the check of each reference and the adjudication
  were all written by Claude, the same model family as the grader. A blind spot they share would not show here, and
  an LLM may grade text written by an LLM more easily than a real candidate's messier answers.
- **The reference is a careful reading of the rubric, not a panel of human graders.** It measures whether the grader
  applies the written rubric and answer key the way they are written. It does not show that the rubric matches what
  a hiring panel would score.
- **Kappa is high by design.** The attempts were built to span the scale, so a grader that knew only each attempt's
  quality level and gave that level's typical reference score would already get a kappa of 0.95, 92% the same band
  and 96% within 1 point (RESULTS.md). Exact agreement (83% against that baseline's 68% in round 1, 77% against 60%
  in round 2) and mean absolute error (0.17 against 0.40; 0.25 against 0.48) are the numbers that show the grader's
  own skill.
- **Only the 4 sessions with answer keys.** For the other 44 the grader writes its own reference answers first, and
  this study says nothing about how well it does that.
- **Two rounds on the same attempts.** Round 2's Points tables were written without seeing the attempts, and the
  sessions that set its reference scores were told not to open round 1's gradings or adjudication, but the decision
  to add the tables came from round 1's results on those attempts, so round 2 is not a fully fresh test.
- **Small.** 20 attempts and 25 scored questions: enough to show large biases and how much gradings vary, not to pin
  down small differences. The intervals give a rough idea of how small: they resample only the 20 attempts, so they
  don't cover the choice of sessions, the model or the reference, and with 20 attempts a percentile bootstrap tends to
  run a little narrow.
- **Scores only.** Unattended runs skip the review, so the "what went wrong" and solution text a user reads is not
  measured here.
- **One model and one CLI version**, named in [RESULTS.md](RESULTS.md). A different model or version can grade
  differently, which is why the gradings are logged with both.
- **"Named the mistake" is a keyword match** on the score file, so it can miss a mistake described in other words, or
  count a word used in passing. Treat it as a rough check; the scores are the measure.
