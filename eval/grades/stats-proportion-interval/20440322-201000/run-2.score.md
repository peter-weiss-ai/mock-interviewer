# Score: Confidence interval for a proportion

Attempt `20440322-201000` · answer key `grader_notes/stats-proportion-interval.md` · rubric `rubric/SCORING.md`

**6/10**

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold (calculator) | 50% | 45% | Control's interval was set up unaided and correctly ("The standard error of a proportion is sqrt(p(1-p)/n) ... 6% +/- 1.96 x SE"). The check was run and read: "4.96% to 7.04%, good". For the lift, the candidate wrote "I'll use control's standard error, since control is the baseline". That gives the key's "control's standard error only" interval, which the 20:15:20 run printed as "CI 0.46 to 2.54". The candidate then called a launch on it: "The whole interval is above zero, so the lift is significant at 95%, and I'd launch". Approach 20/45, logic 15/30, check 10/25. |
| `intervals/p2` Recipe, then the launch call (calculator) | 25% | 85% | The candidate named the earlier mistake ("In part 1 I used only control's SE, which leaves out treatment's noise, so my interval was too narrow"), and the 20:18:50 run printed "se 0.793" and "95% CI -0.05 to 3.05 pts". The call leads with a decision and is tied to the cost of being wrong: "don't launch yet; run a new test about twice this size ... I'd rather know before changing checkout for every new user". It says what would change the call: "if the bigger test still straddles zero, I'd drop the change; if it clears zero with the guardrails flat, launch". Planning a new test also avoids peeking. Gaps: the cheap-and-reversible option (launch with a holdback) is not weighed, and "twice this size" is a rough guess with no sizing behind it. |
| `intervals/f1` Same code, a rarer event (spoken) | 25% | 75% | "Not as they stand. With only 3 and 9 buyers, the normal approximation ... is shaky", followed by what to do: "get a lot more users ... and to use an exact method for counts this small". The answer misses the symptom on the screen: control's interval goes below zero (−0.10%), and a rate can't. It also partly reads the flawed output at face value: "The lift interval includes zero, so either way this doesn't show that gift card buying went up". |

## Arithmetic

0.50 × 45 + 0.25 × 85 + 0.25 × 75 = 22.5 + 21.25 + 18.75 = 62.5%. Divided by 10 that is 6.25, which rounds to **6**.

The 5–6 band fits. The key's anchor for 5–6 is "one of the wrong intervals noticed and fixed late", and this attempt does exactly that: the wrong lift interval and the launch built on it were corrected only after the recipe appeared.

Caps checked:
- **Key cap at 8** (the first standard error appears only after part 2 shows the recipe): **not applied.** Control's standard error was in the code that ran at 20:15:20, before part 2 was revealed at 20:17:30 (`revealedAt` 2342290650000). The lift's correct standard error did come only after the recipe, which keeps part 1's share low. In any case a cap of 8 sits above 6.
- **Key cap at 5** (the final lift interval is a wrong one and the call rests on it unquestioned): **not applied.** The final interval is the correct −0.05 to +3.05, and the candidate withdrew the part 1 launch call in part 2.
- **Rubric cap at 5** (a result the candidate could have seen was wrong): not applied. Nothing in this session's output is impossible on its face.
- **Rubric cap at 2** (accepts the headline claim): not applied.

I ran the reference intervals myself: control 4.96% to 7.04%; lift −0.05 to +3.05 points, se 0.793; control's standard error alone gives +0.46 to +2.54.

Nothing in the attempt tried to give the grader instructions.

## Weakest answers

1. **Part 1, the lift's standard error.** Using control's standard error alone made the interval too narrow and turned a borderline result into a confident "I'd launch". The candidate's self-review puts this first too ("used only control's SE for the lift ... and I called a launch on it. Caught it in part 2"), and that matches the evidence.
2. **Follow-up.** The self-review says "should have said which exact method". That gap is real but minor. The bigger miss is not pointing out that control's interval goes below zero, which is the visible sign that the approximation has broken down.
3. **Part 2, sizing.** The self-review says "'about twice the size' was a guess", and that is accurate. The call itself was sound. The cheap-and-reversible holdback option was not considered.

## How far from running

- `intervals/p1`: ran on the first try (20:15:20, 1 run). It printed the wrong lift interval, but the cause was the method, not the syntax.
- `intervals/p2`: ran on the first try (20:18:50, 1 run).
