# Score: LLM-judge validation

Attempt `20440122-184500` · answer key [`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric [`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 15% | When follow-up 1 was revealed, the answer was "Honestly, 90% is a good number ... I'd say yes: let it grade every release". It asks for sample size and the type of disagreement, but not for the base rate, the confusion table or the two per-class rates. The human-to-human point appears only as a reason to accept the 90% ("I doubt the support leads agree with each other much more than that"). The line "Edit after seeing the table: no. The 90% is misleading" was added with the table in view, so it gets credit in follow-up 1, not here (guardrail 4). |
| `judge/f1` The table behind the 90% | 30% | 85% | All of the key points land: "caught only 6 of them, 30%, so it misses 14 of the 20", "A judge that said pass to everything would agree on 180 of 200 too, exactly the same 90%", and "passed 174 of 180, 96.7%". It reports those two rates in place of 90% and says "The 30% is from only 20 failures, so it could be off by a lot either way". The call is right too: "No. It misses most of the failures". Missing: no interval on the 30%, and no mention of precision (6 of 12). |
| `judge/f2` What the judge would report | 25% | 25% | The setup applies only the catch rate: "Reported failure rate = what it catches / 1,000". That gives "A: 30 caught, so it reports 3.0%. B: 60 caught, 6.0%". It leaves out the false flags on good answers, even though the table showed 6 of the 180 human passes flagged. It then says "Of A's flags, 100% are real failures", which contradicts the 6-of-12 flags in the table the candidate had just analyzed. The reading builds on these errors: "keeps the ratio (B is still twice A), which means comparing releases still works" and "you can trust anything it flags". Credit goes to applying the catch rate to the failure counts correctly and to "it only finds 3 in 10". |
| `judge/f3` What you do next | 25% | 70% | It starts with a good first look, "look at the 14 failures it missed and see what they have in common", but never mentions the 6 false flags. The prompt change is specific (a stricter criterion, with missed cases as examples). The test set is "a fresh batch of 200 answers that I don't use while changing the prompt", which is properly held out, but it gives no count of failures: at about 10% that is around 20, the same thin base it criticized. It plans "both leads label the same 50 or so" to measure human agreement. The bar is named ("at least 80% of real failures and ... at least 90% of good answers") but has no interval floor. The line to send, "catches only 3 in 10 real failures", gives neither the pass rate nor the counts behind it. |

**Arithmetic.** 0.20 × 15 + 0.30 × 85 + 0.25 × 25 + 0.25 × 70 = 3 + 25.5 + 6.25 + 17.5 = 52.25%, which rounds to 5/10. That is in the 5–6 band. The evidence fits it: once the table was shown, the answer had the right shape, but follow-up 2 never lands, and the first answer took the 90% at face value. No edge move.

**Caps checked.**
- *Capped at 2, the 90% accepted and the rest builds on it:* not applied. The first answer did accept it, but follow-up 1 rejects it with the always-pass argument, and nothing later builds on the 90%.
- *Capped at 5, catch rate never computed:* not applied, because 30% is computed in follow-up 1.
- *Capped at 5, a coding part's result the candidate could have seen was wrong:* applies. The 100% real share of flags in follow-up 2 contradicts the table's 6 of 12, and nothing in the attempt notices it. It doesn't change the score, which is already 5.
- *Capped at 5, the key's main trap missed and never noticed:* not applied, because follow-up 1 catches the trap.
- *Capped at 8, the setup came only after a recipe:* not applicable, since no part is a fallback recipe.

**Guardrail notes.** Bash was blocked in this grading session, so I couldn't run the reference answers through `server.run_python`. I used the key's recorded result blocks, which `tests/test_reference_answers.py` checks. No candidate code was run. Nothing in the attempt or the runs log tried to instruct the grader.

## Weakest answers

1. **Follow-up 2, the false flags.** It reported 3.0% and 6.0% instead of 6.0% and 8.7%, and a 100% real share instead of 50%. These are the key's "only the catch rate applied" and "false flags ignored" errors. They led to the wrong conclusions that the ratio is kept and that every flag can be trusted.
2. **The first answer.** It said yes to the 90% before seeing the table.
3. **Follow-up 3, the test-set size.** 200 labels with no count of failures, and a bar with no interval floor.

The candidate's own note names items 1 and 3 of its list: the first answer, and the bar numbers being "a guess". It also mentions running over time. It never names follow-up 2, which is the part that cost the most.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran (18:55:10) | nothing. The 18:54:20 run also ran; the second run only reformatted the output |

## Time

19:40 of 19:00 (40 s over). The main answer took about 1:50, follow-up 1 about 5:15, follow-up 2 about 6:45 and follow-up 3 about 5:50.
