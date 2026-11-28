# Score: LLM-judge validation

Attempt `20440211-174500` · answer key
[`grader_notes/evals-judge-validation.md`](../../../../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 2/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 35% | Leads with the wrong call: "Probably yes. 90% is a strong result". It never makes the always-pass argument. What it asks for is good: "the two-by-two table", "how many of the labeled answers the humans failed", whether the sample is "a random sample of real answers", and "how often the two support leads agree with each other". |
| `judge/f1` The table behind the 90% | 30% | 15% | Reads the off-diagonal cells correctly ("14 are answers the humans failed and the judge passed") and spots that the judge is lenient ("fails 6% of answers (12 of 200) where the humans fail 10%"). But it says "The table mostly backs up the 90%". It never computes the catch rate (6/20 = 30%) or the share of good answers passed (174/180), never says that the numbers rest on only 20 failures, and gives the wrong call: "Yes, with a spot check". |
| `judge/f2` What the judge would report | 25% | 10% | The setup is written down, but it is the wrong model: "it gets 90% of the real failures … Reported failure rate = 0.9 * true rate". That uses agreement as the catch rate and leaves out the false flags. So A is 9.0% and B is 18.0%, and the precision is "about 90%", where the key has 6.0%, 8.7% and 50%. The reading follows from those numbers and is wrong: "fine for comparing releases … and for finding failures to fix, since 9 in 10 of its flags are real". The only credit is for writing the setup in a form someone could check. |
| `judge/f3` What you do next | 25% | 45% | A good first look ("read the 20 answers where it disagreed … look for a pattern") and specific prompt changes ("explain its reasoning before giving the verdict", "add a few of those 20 as examples"). A weak extra: "try a bigger model". Item 2 is good in shape: a fresh set of 150 labels, held out ("I don't look at while tuning"), with both leads labeling so that their agreement is measured. It gives no count of failures (about 15 at a 10% rate). The bar is "at least 95% agreement", which the key lists as weak, and the line to the team repeats "matches the support leads on 90%". |

**Arithmetic.** 0.20 × 35 + 0.30 × 15 + 0.25 × 10 + 0.25 × 45 = 7 + 4.5 + 2.5 + 11.25 = 25.25%, which rounds to
3/10. That is in the 3–4 band: some parts land (the requests in the main part and the plan in follow-up 3), but the
main trap is missed. The evidence fits that band, so the score does not move before the caps.

**Caps checked.**
- **Cap of 2 (the 90% accepted, and the rest built on it): applied.** The main part says "Probably yes. 90% is a
  strong result". Follow-up 1 says "The table mostly backs up the 90%" and "Yes". Follow-up 2's whole setup is "The
  judge agrees with the humans 90% of the time, so I'll assume it gets 90% of the real failures". Follow-up 3's bar
  and message are both stated as agreement.
- **Cap of 5 (the catch rate never computed, and the candidate doesn't notice): applies too.** No part computes
  6/20. The self-review says "wasn't sure how to use the table", but it doesn't name the catch rate as the missing
  number. The cap of 2 is lower, so it decides the score.
- **Cap of 5 (the key's main trap missed and never noticed): applies.** It is already covered by the cap of 2.
- **Cap of 8 (fallback recipe): not applicable.** No part is a recipe.
- **Cap of 5 (coding result plainly wrong): not applied on its own.** 9.0% and 18.0% are not impossible on their
  face. Their mistake is already counted in the cap of 2.

Final score: 25.25% → 3, capped at **2/10**.

Nothing in the attempt or the runs log asked the grader to do anything.

## Weakest answers

1. **Follow-up 1, the catch rate.** The candidate read the 14 misses correctly but never divided them by the 20
   failures. That is the number that overturns the 90%, and the "Yes" follows from not computing it.
2. **Follow-up 2, the model of the judge.** "0.9 × true rate" uses agreement as the catch rate and drops the false
   flags on good answers. As a result, both reported rates and the 90% precision are wrong.
3. **The main answer, the opening call.** "Probably yes" with no point that agreement depends on how common failures
   are.
4. **Follow-up 3, the bar.** "95% agreement" is still the wrong measure, and 150 labels gives no stated count of
   failures.

The candidate's own note gets item 2 (follow-up 2) right, saying "wasn't sure how to use the table … so I went with
the 90%". The note then points the wrong way on follow-up 1: "Should have given kappa … as well as the agreement". The
missing numbers there were the catch rate and the share of good answers passed. On follow-up 3 the note's doubt is
right: "150 fresh labels might be on the small side". The real gap, though, is the number of failures and the
agreement-based bar.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran | nothing: both runs ran (17:51:10 and 17:51:40). The second only changed the format to percentages. |

## Time

12:35 of 19:00 (no pauses, no overtime). Main part about 1.5 minutes, follow-up 1 about 2.5, follow-up 2 about 3.5,
follow-up 3 about 5.
