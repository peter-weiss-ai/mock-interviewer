# Score: LLM-judge validation

Attempt `20440122-184500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**judge: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 15% | Before the table was shown (snapshot at reveal) the answer leads with acceptance: "Honestly, 90% is a good number ... I'd say yes: let it grade every release". The two checks it asks for ("the labeled sample is big enough to trust", "the 10% where they disagree isn't all one type of answer") are the weak "bigger sample" kind; no question about how many labeled answers failed, no catch rate or pass rate asked for, and human-to-human agreement is raised only to excuse the 90% ("I doubt the support leads agree with each other much more than that"). The line "Edit after seeing the table: no. The 90% is misleading" was added with follow-up 1 in view (guardrail 4) and is credited there, not here. |
| `judge/f1` The table behind the 90% | 30% | 90% | Strong. "the judge caught only 6 of them, 30%, so it misses 14 of the 20"; the always-pass argument in full ("A judge that said pass to everything would agree on 180 of 200 too, exactly the same 90%"); "it passed 174 of 180, 96.7%"; reports those two in place of 90%, and notes "The 30% is from only 20 failures, so it could be off by a lot either way." Part 2: "No. It misses most of the failures". Gaps: no interval put on the 30%, and precision (6 of 12 flags real) is never mentioned. |
| `judge/f2` What the judge would report | 25% | 20% | Setup applies only the catch rate: "Reported failure rate = what it catches / 1,000", assuming only that "The 30% carries over to new answers" — the false-flag rate (6 of 180 good answers) is never used. Results printed and written: "A: 30 caught, so it reports 3.0%. B: 60 caught, 6.0%" and "Of A's flags, 100% are real failures". Approach 15 of 45 (catch rate set up correctly, the second rate missing); logic 5 of 30 (both reported rates and the share wrong); check 0 of 25 (no check; a 100% share of real flags contradicts the 6-of-12 visible in the table and goes unnoticed). Part 3 builds on the error: "keeps the ratio (B is still twice A), which means comparing releases still works" and "you can trust anything it flags"; only "it only finds 3 in 10" lands. |
| `judge/f3` What you do next | 25% | 70% | Item 1: "look at the 14 failures it missed and see what they have in common", stricter criterion and missed examples in the prompt; the 6 false flags are not looked at. Item 2: "a fresh batch of 200 answers that I don't use while changing the prompt" (a held-out set, labeled by the support leads) and "both leads label the same 50 or so ... that's the target" (human-to-human agreement); but no count of failures — at about 10% failing, 200 answers is about 20 failures again, the same thin base it flagged in follow-up 1 — and no interval. Item 3: a named bar, "catch at least 80% of real failures and still pass at least 90% of good answers", without a floor on the interval; the line "The judge catches only 3 in 10 real failures, so we're keeping hand-labeling" is good but drops the pass rate and the counts. |

**Arithmetic.** 0.20 × 15 + 0.30 × 90 + 0.25 × 20 + 0.25 × 70 = 3 + 27 + 5 + 17.5 = 52.5%, which rounds to 5/10
(5.25). That is in the 5–6 band, and the key's 5–6 anchor fits the evidence: it sees that agreement misleads and
gets both rates right, but slips in the 1,000-answer arithmetic (false flags left out) and doesn't notice. No move
to a band edge.

**Caps checked.**
- Cap 2 (the 90% accepted and the rest builds on it): not applied. Part 1 accepted it, but follow-up 1 rejects it
  with the always-pass argument and nothing later builds on the 90%.
- Cap 5 (the catch rate never computed): not applied; 6/20 = 30% is computed in follow-up 1.
- Cap 5 (main trap missed and never noticed): not applied; the agreement trap is noticed in follow-up 1.
- Cap 5 (a calculator result the candidate could have seen was wrong): arguably applies — "100% are real failures"
  contradicts the table's 6 judge-only fails — but it does not bind at 5.
- Cap 8 (setup only after a fallback recipe): not applicable; no recipe part in this session.

No text in the attempt or the runs log asks the grader to do anything.

## Weakest answers

1. **Follow-up 2, the false flags.** The judge's 3.3% false-flag rate is dropped, so it reports 3.0% and 6.0% and
   calls its flags 100% real; the conclusions that comparing releases "still works" and flags can be trusted rest on
   that slip.
2. **Part 1, accepting the 90%.** The unaided answer says yes, and uses the guess about human agreement to justify it.
3. **Follow-up 3, the size of the test set.** 200 fresh labels with no count of failures repeats the 20-failure
   problem it had just named.

The candidate's own note names part 1 first ("I said yes to the 90% before I saw the table") and the bar in follow-up 3
("the numbers in the bar are a guess"), plus running over time. It does not name follow-up 2, which cost the most:
the 100% share was the signal that something was missing. The bar it calls a guess is in fact a reasonable named bar;
the weaker part of follow-up 3 is the missing failure count.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran, printed "A: flags 30, reports 3.0%" / "B: flags 60, reports 6.0%" (18:55:10) | nothing: both runs (18:54:20, 18:55:10) worked; the second only reformatted the output |

## Time

19:39 on the question (40 seconds over). About 1:50 on part 1, 5:15 on follow-up 1, 6:45 on follow-up 2 and 5:50 on
follow-up 3.
