# Score: LLM-judge validation

Attempt `20431213-180500`, a made-up candidate's sample attempt · answer key
[`grader_notes/evals-judge-validation.md`](../grader_notes/evals-judge-validation.md) · rubric
[`rubric/SCORING.md`](../rubric/SCORING.md)

**Score: 7/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `judge/main` Is the judge good enough? | 20% | 80% | Leads with "Not yet, not on that number", and gives the always-pass argument ("a judge that says pass to everything also agrees ninety percent of the time"). Writes the question and the assumption (about ten percent fail) and asks for the two-by-two table. Missing: how well the two humans agree with each other, and whether the labeled answers look like production. |
| `judge/f1` The table behind the 90% | 30% | 65% | "It catches 30% of real failures and misses 14": right, and the call ("it misses 7 out of 10") is right. But "of the 188 answers the judge passed, 174 were really fine, so it gets 92.6% of the good ones right" is the share of its passes that are right, not the share of good answers it passes (174 of 180, 96.7%). Nothing on how few failures the 30% rests on. |
| `judge/f2` What the judge would report | 25% | 70% | The setup is written first and is right in shape: caught failures plus false flags, over 1,000, and precision as caught over flagged. The false-flag rate is applied to all 1,000 answers instead of the 900 good ones, which gives 6.3% and 9.3% (the key's 6.0% and 8.7%) and a precision of 47% for A (50%). The reading is right: it ranks the releases correctly and squeezes the gap. |
| `judge/f3` What you do next | 25% | 70% | A good first look (read the 14 misses for a pattern), a specific prompt change, and a held-out set of new labels. The size is "200 new answers" with no number of failures: at a 10% failure rate that is about 20, and the catch rate's interval stays wide. A named bar and a one-line message, both good. |

**Arithmetic.** 0.20 × 80 + 0.30 × 65 + 0.25 × 70 + 0.25 × 70 = 16 + 19.5 + 17.5 + 17.5 = 70.5%, which rounds to 7/10.
That is in the 7–8 band (the right approach, with one real gap: the second rate in follow-up 1 is the wrong
quantity), which fits the evidence.

**Caps checked.** "The 90% accepted": not applied, it is rejected in the first sentence. "The catch rate never
computed": not applied, 30% is in follow-up 1.

## Weakest answers

1. **Follow-up 1, the second number.** 92.6% answers "when the judge passes something, how often is it right?", not
   "what share of good answers does it pass?". The table's column total (180) is the denominator for the second.
2. **Follow-up 3, the size of the test set.** 200 labels at a 10% failure rate is about 20 failures, the same thin
   base as the table being criticized.
3. **Follow-up 2, the false flags.** Applied to all 1,000 answers instead of the good ones.

The candidate's own note lists the same three, and was unsure about the 92.6%: the doubt was right.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `judge/f2` | 2 | ran | a misspelled variable name in the first run (`flaged`), fixed in one try |

## Time

18:20 of 19:00. The main answer took under 3 minutes, follow-up 1 about 5, follow-up 2 about 6 and follow-up 3
about 4.5.
