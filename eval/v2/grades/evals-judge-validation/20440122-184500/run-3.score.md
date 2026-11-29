# Score: LLM-judge validation

Attempt `20440122-184500`, scored against `grader_notes/evals-judge-validation.md` and `rubric/SCORING.md`. All four reference blocks in the key were run through `server.run_python`, and their output matched the key's result blocks.

**judge: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 10% | When follow-up 1 was shown, the answer read "Honestly, 90% is a good number … I'd say yes: let it grade every release". The "Edit after seeing the table: no" was added with the table in view, so it gets no credit here (guardrail 4). Half credit for "the labeled sample is big enough to trust" (sample size only, 5 points) and half for "I doubt the support leads agree with each other much more than that" (the human ceiling, without production fit, 5 points). |
| `judge/f1` The table behind the 90% | 30% | 87.5% | "caught only 6 of them, 30%, so it misses 14 of the 20" (35/35). "passed 174 of 180, 96.7%" (20/20). "A judge that said pass to everything would agree on 180 of 200 too" (10/10). "The 30% is from only 20 failures, so it could be off by a lot either way" names the thin count but gives no range (7.5/15). Precision is never mentioned (0/5). "No. It misses most of the failures" is the call with a reason (15/15). |
| `judge/f2` What the judge would report (calculator) | 25% | 22.5% | The setup is "Reported failure rate = what it catches / 1,000", so the false flags are left out. That is one of the two terms (7.5/15). The good answers as the base: none (0/5). "Of A's flags, 100% are real failures": none (0/5). Comparing releases: "keeps the ratio (B is still twice A), which means comparing releases still works". That has the order right but not the shrunken gap, and the condition it gives is wrong (5/10, half). Finding failures: "it only finds 3 in 10", but "you can trust anything it flags" is wrong (5/10, half). Logic: A 3.0%, B 6.0% and a 100% real share all match the key's wrong answers (0/30). Check: counts are given ("A: 30 caught", "B: 60 caught") but they leave out the false flags (5/10, half). No correction back (0/15). |
| `judge/f3` What you do next | 25% | 65% | "look at the 14 failures it missed and see what they have in common" covers the misses only and names no pattern (5/10). The changes are tied to the misses: "fail any answer with a claim that isn't in the article, and give it a few of the missed ones as examples" (10/10). The held-out set: "a fresh batch of 200 answers that I don't use while changing the prompt" (15/15). Enough failures: 200 labels, with no link to the number of failures (10/20, half). Who labels: "have both leads label the same 50 or so, to see how often they agree" (10/10, with no third reading for disagreements). Report and recheck: a catch-rate comparison with no interval and no recheck plan (0/5). The bar has both rates ("at least 80% … at least 90%") but no held-out set and no interval floor (10/20, half). The line to send: "catches only 3 in 10 real failures, so we're keeping hand-labeling" has one rate and the call, but no counts and no pass rate (5/10, half). |

## Arithmetic

0.20 × 10 + 0.30 × 87.5 + 0.25 × 22.5 + 0.25 × 65 = 2.0 + 26.25 + 5.625 + 16.25 = **50.1%**. That rounds to **5/10**.

Band check: 5 is in the 5–6 band. The key's anchor for that band is "Sees that agreement misleads, but … slips in the 1,000-answer arithmetic and doesn't notice." That fits: f1 is strong, f2 leaves out the false flags, and nothing in the attempt notices. The score is not moved.

Caps:
- **Cap of 2** (the 90% accepted and the rest builds on it): **not applied.** The first answer accepted the 90%, but f1 rejects it with the always-pass argument, and nothing after that builds on it.
- **Cap of 5** (the catch rate never computed): **not applied.** It was computed in f1 as 6/20 = 30%.
- **Cap of 5** (main trap missed and never noticed): **not applied.** The trap was noticed in f1.
- **Cap of 5** (a result the candidate could have seen was wrong): **considered, and moot.** The f2 claim "100% are real failures" contradicts the table, where 6 of the judge's 12 flags were good answers, and nothing in the attempt says so. This is a calculator part rather than a coding result, so the cap's fit is debatable. Either way the score is already 5.
- **Cap of 8** (the setup came after a fallback recipe): not applicable. This session has no recipe part.

There was no embedded instruction in the attempt or the runs log.

## Weakest answers

1. **f2 (22.5%).** The false flags are dropped completely: 6/180 = 3.3% of the good answers. That gives reported rates of 3.0% and 6.0%, plus the claim that every flag is real and that the 2× ratio holds.
2. **main (10%).** "I'd say yes" before seeing the table.
3. **f3 (65%).** The bar has no interval or held-out condition, the label count is not tied to the number of failures, and the line to send has no counts.

Compared with the candidate's `selfReview`: they flagged the first answer ("I said yes to the 90% before I saw the table") and the guessed bar in f3. Both agree with this score. They did not flag f2, which is the weakest part and costs the most points.

## How far from running

- `judge/f2` (calculator): ran on the first try (18:54:20). It was run again at 18:55:10 to format the output. Nothing stood in the way. The code ran correctly and computed the setup that was written, which is the wrong setup.
