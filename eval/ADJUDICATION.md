# Where the grader and the reference disagreed

13 of the 75 gradings, on 6 of the 25 questions, gave a score other than the reference, always by 1 point. Each of
the 6 went to a separate reviewer (Claude Code in a fresh session, with only the rules, the attempt, the reference
and the three score files), asked to score the question itself first and then say which side follows the written
rubric and answer key more faithfully. It had both sides in front of it while scoring, so its own score is not blind,
and it is the same model as the grader: read its verdicts as a careful second opinion, not a ruling. The reference
scores were not changed afterwards: they were set before any grading, and changing them now would bias the
comparison.

| Attempt | Question | Reference | Gradings | Reviewer's score | Verdict | What the two sides differ on |
|---|---|---|---|---|---|---|
| `20440125-094500` | dedup | 7 | 8, 8, 8 | 7 | either is defensible | how much of the 45% approach share and the 25% check share to give when only some of the key's points are met |
| `20440117-201500` | loan | 6 | 6, 5, 5 | 6 | either is defensible | how much a spoken follow-up earns when it gives a stop rule but approves on expected value alone and misreads the loss cap |
| `20440112-073000` | fraud | 7 | 7, 7, 8 | 7 | either is defensible | how much a threshold choice loses for a cost stated without its parts and a thin "what would change it" |
| `20440411-210500` | intervals | 2 | 3, 3, 3 | 2 | the reference | the grader gave the code in a calculator part some credit; SCORING.md says the code earns nothing there |
| `20440126-213000` | loan | 3 | 2, 3, 3 | 3 | the reference | one grading used the answer key's 1-2 anchor ("no expected-value setup") where its 3-4 anchor fits better |
| `20440402-123000` | intervals | 5 | 4, 4, 4 | 4 | the grader | the reference skipped a band move: the key's 3-4 anchor describes this attempt, and a cap of 5 doesn't stop a move below it |

**What it says about the rubric.** 3 of the 6 disagreements come from a gap in [SCORING.md](../rubric/SCORING.md), not
from a grader error: it splits a coding part into shares (45% approach, 30% logic, 25% check) but doesn't say how to
divide a share when only some of the answer key's points for it are met, and the spoken parts have no split at all.
On an attempt near a rounding line, that freedom is worth a point. That calls for a per-point split for each share in
the answer keys. The other 3 are slips: two by the grader (one repeated in all three of its gradings), which call for
a sharper line in GRADING.md about calculator code and anchors, and one by the reference.
