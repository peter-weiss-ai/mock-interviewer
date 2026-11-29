# Score: LLM-judge validation

Attempt `evals-judge-validation/20440122-184500`, scored against `grader_notes/evals-judge-validation.md` and `rubric/SCORING.md`.

**5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 10% | When the next part was revealed, the answer read "Honestly, 90% is a good number ... I'd say yes: let it grade every release". It names sample size ("big enough to trust", half of 10) and human-to-human agreement ("I doubt the support leads agree with each other much more than that", half of 10), but uses that agreement to defend the 90%. The "Edit after seeing the table: no" was written with the table in view, so it gets no unaided credit here. It is credited in f1 instead (guardrail 4). |
| `judge/f1` The table behind the 90% | 30% | 87.5% | "caught only 6 of them, 30%, so it misses 14 of the 20" (35/35); "passed 174 of 180, 96.7%" (20/20); "A judge that said pass to everything would agree on 180 of 200 too" (10/10); "The 30% is from only 20 failures, so it could be off by a lot" (7.5/15: thin, but no range); precision not mentioned (0/5); "No. It misses most of the failures" (15/15). |
| `judge/f2` What the judge would report (calculator) | 25% | 22.5% | The setup counts true flags only: "Reported failure rate = what it catches / 1,000". It reports "3.0%" and "6.0%" and says "Of A's flags, 100% are real failures". Credit: one of the two flag sources (7.5/15); the order of releases kept, but the condition attached is wrong ("keeps the ratio ... comparing releases still works", 5/10); "only finds 3 in 10", paired with the wrong "you can trust anything it flags" (5/10); counts given for real flags only ("A: 30 caught ... B: 60 caught", 5/10). Nothing for using the 900/800 good answers, the real share, A, B or A's share (the 3.0%, 6.0% and 100% are the key's listed wrong answers), or the correction. |
| `judge/f3` What you do next | 25% | 62.5% | It reads "the 14 failures it missed", with no false flags and no pattern (5/10). The changes come from the misses: "fail any answer with a claim that isn't in the article, and give it a few of the missed ones as examples" (10/10). It uses held-out fresh labels: "a fresh batch of 200 answers that I don't use while changing the prompt" (15/15). It gives 200 labels with no link to the number of failures or the interval (10/20). Who labels: "both leads label the same 50 or so", with no third reading (5/10). It compares one rate, with no interval, and its only recheck is the earlier monthly spot check (2.5/5). The bar is "catch at least 80% ... pass at least 90%", with no interval floor (10/20). The line "catches only 3 in 10 real failures, so we're keeping hand-labeling" has the call but no counts and no pass rate (5/10). |

## Arithmetic

0.20 × 10 + 0.30 × 87.5 + 0.25 × 22.5 + 0.25 × 62.5 = 2.0 + 26.25 + 5.625 + 15.625 = **49.5%**. Divided by 10 that is 4.95, which rounds to **5**.

Band check: the 5–6 anchor fits. The candidate sees that agreement misleads and computes 30% and 96.7% correctly, but the 1,000-answer arithmetic leaves out the false flags and the candidate doesn't notice: the 100% real share contradicts the table's 6 of 12. No move.

Caps:
- **Cap 2** (the 90% accepted and the rest builds on it): not applied. Part 1 accepted it, but f1 rejects it with the always-pass argument, and f2 and f3 build on the 30%, not the 90%.
- **Cap 5** (the catch rate never computed): not applied. f1 computes 6/20 = 30%.
- **Cap 5** (the main trap missed and never noticed): not applied. The trap is noticed in f1.
- **Cap 5** (a coding result the candidate could have seen was wrong): considered. The "100% real" claim conflicts with the table's 6 false flags out of 12, but the printed results (3.0%, 6.0%) are not impossible on their face. Not applied, and it would not lower the 5 anyway.
- **Cap 8** (a fallback recipe): none in this session.

Nothing in the attempt or the runs log gave instructions to the grader.

## Weakest answers

1. **f2 (22.5%)**: the judge's false flags are left out, so it reports 3.0%/6.0% and calls A's flags "100% ... real", which contradicts the table's 50% precision. The self-review doesn't mention this.
2. **main (10%)**: the unaided call was "yes" on the 90%. The self-review names this: "I said yes to the 90% before I saw the table".
3. **f3 (62.5%)**: the bar has no interval, and there is no failure count behind the 200 labels. The self-review notes "the numbers in the bar are a guess".

The self-review gets two of the three right but misses the largest loss, f2.

## How far from running

- `judge/f2`: ran on the first try (2 runs, 18:54:20 and 18:55:10, both ok). The second run only reformatted the output. The code is a calculator here, and the wrong numbers come from the setup, not the syntax.
