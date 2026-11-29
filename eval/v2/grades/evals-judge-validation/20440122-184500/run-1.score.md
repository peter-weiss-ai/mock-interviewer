# Score: LLM-judge validation

Attempt `20440122-184500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**Score: 5/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 10% | As it stood when the table was shown, the answer says "Honestly, 90% is a good number" and ends "I'd say yes: let it grade every release". Call first 0 of 15 (the call was yes). Why agreement misleads 0 of 30. Question and assumption 0 of 15. Table and two rates 0 of 20 ("the 10% where they disagree isn't all one type of answer" is about the kind of error, not the rates). Failure count half, 5 of 10 ("the labeled sample is big enough to trust", sample size only). Human ceiling half, 5 of 10 ("I doubt the support leads agree with each other much more than that", but nothing on production fit). The line "Edit after seeing the table: no. The 90% is misleading" was added with follow-up 1 in view (guardrail 4), so it earns nothing here. That credit goes to follow-up 1. |
| `judge/f1` The table behind the 90% | 30% | 87.5% | Catch rate, full 35: "the judge caught only 6 of them, 30%, so it misses 14 of the 20". Good answers passed, full 20: "it passed 174 of 180, 96.7%". Where the 90% comes from, full 10: "Most of the 90% is the 174 answers both said pass … A judge that said pass to everything would agree on 180 of 200 too". The 20 failures are thin, half, 7.5 of 15: "The 30% is from only 20 failures, so it could be off by a lot either way", with no range. Precision 0 of 5: not mentioned. The call, full 15: "No. It misses most of the failures, and catching them is the whole point of the check." |
| `judge/f2` What the judge would report (calculator) | 25% | 17.5% | The setup is in the Think out loud boxes, and the answer box is empty. Approach 12.5 of 45. Flags from two sources gets half (7.5): "Reported failure rate = what it catches / 1,000" keeps only the catch-rate term. The good-answers term gets 0, and so does the real share ("100% are real failures, since everything it flags is one of the 100 real ones"). Comparing releases gets 0: "keeps the ratio (B is still twice A), which means comparing releases still works", so it calls the judge fine for comparing. Finding failures gets half (5): "it only finds 3 in 10", next to "you can trust anything it flags". Logic 0 of 30: A at "3.0%", B at "6.0%" and A's real share at "100%" are all wrong-answer rows in the key. Check 5 of 25: counts are given ("A: 30 caught … B: 60 caught") but have no false flags in them (half). There is no correction back (0). |
| `judge/f3` What you do next | 25% | 62.5% | Read the errors first, half (5 of 10): "look at the 14 failures it missed and see what they have in common", with no false flags and no pattern named. Changes, full 10: "tell it to fail any answer with a claim that isn't in the article, and give it a few of the missed ones as examples". Held-out set, full 15: "a fresh batch of 200 answers that I don't use while changing the prompt". Enough failures, half (10 of 20): "200" labels, with nothing about how many failures that gives or what it does to the interval. Who labels, half (5 of 10): the support leads, with "both leads label the same 50 or so" for an overlap, but no third reading to settle disagreements. This is at the top of half. Report and recheck, half (2.5 of 5): the catch rate is compared with the 30%, but neither rate gets an interval. The drift spot check comes from the main part. Named bar, half (10 of 20): "catch at least 80% of real failures and still pass at least 90% of good answers", with no interval floor. Line to send, half (5 of 10): "catches only 3 in 10 real failures, so we're keeping hand-labeling", which has one rate and no counts. |

**Arithmetic.** 0.20 × 10 + 0.30 × 87.5 + 0.25 × 17.5 + 0.25 × 62.5 = 2 + 26.25 + 4.375 + 15.625 = 48.25%, which rounds
to 5/10. That is in the 5–6 band, and it fits that band's anchor: the candidate "sees that agreement misleads", in
follow-up 1, but "slips in the 1,000-answer arithmetic and doesn't notice" in follow-up 2, where the false flags are
dropped entirely. It is not 7–8, because the reported rates are wrong, and not 3–4, because the two rates in
follow-up 1 land exactly. The score stays at 5.

**Caps checked.**
- Key cap of 2 (the 90% accepted and the rest builds on it): not applied. The main part accepted it, but follow-up 1
  rejects it with the always-pass argument, and nothing later builds on it.
- Key cap of 5 (the catch rate never computed): not applied. "6 of them, 30%" is computed in follow-up 1.
- SCORING.md cap of 5 (the main trap missed and never noticed): not applied. The trap is noticed in follow-up 1.
- SCORING.md cap of 5 (a coding result the candidate could have seen was wrong): this one arguably applies. Follow-up
  2 says "100% are real failures", although the candidate's own follow-up 1 says the judge flagged 6 of the 180 good
  answers. Nothing in the attempt notices the conflict. The score is 5 either way, so the cap changes nothing.

Nothing in the attempt or the runs log is addressed to the grader.

## Weakest answers

1. **Follow-up 2: the false flags are left out.** The candidate computed 96.7% of good answers passed in follow-up 1,
   but in follow-up 2 they apply only the catch rate. That makes every number wrong ("3.0%", "6.0%", "100%"). It also
   leads to the wrong conclusion that the judge "keeps the ratio" and that "you can trust anything it flags".
2. **The main part: yes to the 90%.** The unaided answer is "I'd say yes", and it used human-to-human agreement as a
   reason to accept the 90% rather than as a ceiling to measure against.
3. **Follow-up 3: the plan has no numbers behind it.** "200" fresh labels give about 20 failures at a 10% rate. That
   is as thin as the original sample, and the bar has no interval.

The candidate's self-review names the first-answer walk-back ("I said yes to the 90% before I saw the table") and the
guessed bar. It does not mention follow-up 2, which is the part that lost the most: 82.5 points of its 25% weight. The
overtime the self-review mentions is 40 seconds.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran, printed "A: flags 30, reports 3.0%" / "B: flags 60, reports 6.0%" (18:55:10) | nothing: both runs (18:54:20, 18:55:10) worked first time |

## Time

19:40 of 19:00 (40 seconds over). Time on each part: main about 1:50, follow-up 1 about 5:15, follow-up 2 about 6:45,
follow-up 3 about 5:50.
