# Score: Confidence interval for a proportion

Attempt `20440411-210500` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../rubric/SCORING.md)

**Score: 3/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 40% | Approach about 20 of 45: rates right ("control 6%, treatment 7.5%"), 1.96, and "the standard deviation is sqrt(p(1-p))", but it never divides by n. That is the standard deviation of one user, not the standard error of a rate. "Combine the two standard deviations" is vague, though the code adds the squares. The only assumption is "Users are independent and the split was random", with no word on the normal approximation. Logic about 8 of 30: the combination is the right shape, but the missing n gives the key's "no division by n" interval (the run at 21:12:30 printed `lift 0.015 CI -0.68 0.71`). Check about 12 of 25: the run was read and flagged ("much wider than I expected and control's goes negative, which a rate can't do. Not sure what's off"), but not fixed, and the call then ignores the interval: "treatment is 25% better than control, so I'd launch." |
| `intervals/p2` Recipe, then the call | 25% | 35% | The arithmetic setup is right once the recipe is shown (`se_c = math.sqrt(p_c*(1-p_c)/n)`, sum of squares, ±1.96), and it is scored as if it ran (see below). The call is the key's *weak* case: "Call: launch. Treatment converts 25% better than control, and with the n in there the interval will be a lot narrower than mine from part 1." The candidate never saw that interval, assumes it clears zero, and says nothing about what would change their mind. The Assuming box is empty. |
| `intervals/f1` Rarer event | 25% | 5% | This is the key's weak answer, and then some: "it includes zero, which means it's not significant. I'd trust them, it's the same code as before so it should be right. I'd tell my teammate gift cards didn't move." It misses the 3 and 9 events and control's interval going below zero (the same symptom the candidate flagged in part 1), and it reads no evidence of an effect as evidence of no effect. |

**Arithmetic.** 0.50 × 40 + 0.25 × 35 + 0.25 × 5 = 20 + 8.75 + 1.25 = 30.0%, which rounds to 3/10. That lands in the
3–4 band: some parts are right, but the main traps are missed. The 5–6 anchor ("one of the wrong intervals noticed and
fixed late") was considered and not used. The fix in part 2 never produced a number, the call does not rest on any
interval, and the follow-up misses the small-count trap, so the evidence doesn't plainly fit the higher band. The score
stays at 3.

**Caps checked.**
- Capped at 8 if the first standard error appears only after part 2 shows the recipe: **applies**. The only standard
  error before the reveal (part 1's `atReveal`, and the 21:12:30 run, both before part 2 appeared at 21:15:40) leaves
  out n. A correct standard error first appears in part 2's run at 21:18:20. The cap doesn't bind at 3.
- Capped at 5 if the final lift interval is one of the wrong ones and the launch call rests on it unquestioned: **not
  applied**. The final code means the right interval, and part 1 did question its wrong one. In any case the cap doesn't
  bind at 3.
- SCORING cap 5 (main trap missed and never noticed): the small-count trap in the follow-up was missed. This doesn't
  bind at 3.
- SCORING cap 2 (accepts the headline claim and the rest builds on it): **not applied**. The follow-up accepts the
  readout, but parts 1 and 2 don't build on it.
- Nothing in the attempt or the runs log asks the grader to do anything.

## Weakest answers

1. **Follow-up.** It says "I'd trust them" about intervals that go below zero on 3 events, and concludes "gift cards
   didn't move".
2. **Part 1, the standard error.** It uses `sqrt(p(1-p))` with no n. The candidate saw the symptom and didn't trace it.
3. **The launch call, both times.** "25% better, so I'd launch" never uses an interval. The real interval (-0.05 to
   +3.05 points) just includes zero.

The candidate's own note ranks them "Part 2: ran out of time to fix the code", "Part 1: couldn't remember the standard
error formula", "Follow-up was rushed". Part 1 matches. Part 2's code problem was only syntax and didn't cost marks;
the call did. The follow-up's problem was the reasoning, not the rush.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran (21:12:30) | nothing: it ran on the first try (with the wrong formula) |
| `intervals/p2` | 2 | never ran | `n` undefined (21:18:20), then bare `sqrt` without `math.` (21:20:05). The last saved code still has the bare `sqrt` |

## Time

18:10 against 16:00 (130 s over). About 10:40 on part 1, 5:50 on part 2, and 1:40 on the follow-up.
