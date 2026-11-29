# Score: Confidence interval for a proportion

Attempt `20440322-201000` · answer key
[`grader_notes/stats-proportion-interval.md`](../../../../../grader_notes/stats-proportion-interval.md) · rubric
[`rubric/SCORING.md`](../../../../../rubric/SCORING.md)

**intervals: 6/10** (the session's only scored question, so the session score is 6.0)

| Part | Weight | Score | Evidence |
|---|---|---|---|
| `intervals/p1` Two intervals, cold | 50% | 45% | Approach 25 of 45: one-rate SE written in full, "sqrt(p(1-p)/n)" (15), and "1.96 x SE" (5); the lift's SE is "control's standard error, since control is the baseline", one group only (0); "n = 2,000 per group is big enough for the normal approximation" names the approximation but not the 120 and 150 events (5 of 10). Logic 10 of 30: control's interval as meant, 4.96 to 7.04 (10); the lift's interval 0.46 to 2.54 is the "control's standard error only" wrong answer (0). Check 10 of 25: reads the lift as a clear win, "The whole interval is above zero, so the lift is significant at 95%, and I'd launch" (0); the control interval was run (20:15:20) and read against "roughly a point either side of 6% ... good" (10). |
| `intervals/p2` The recipe, then the call | 25% | 82.5% | Approach 32.5 of 45: one call, "don't launch yet; run a new test about twice this size" (20); cost and guardrails named, "I'd rather know before changing checkout for every new user", "guardrails flat", but not as a cheap-and-reversible vs costly condition that moves the call (12.5 of 25). Logic 30 of 30: printed "95% CI -0.05 to 3.05 pts" at 20:18:50 (10); "leans positive, best guess +1.5 points, but it can't rule out zero" weighs both sides (20). Check 20 of 25: concrete mind-changers, "if the bigger test still straddles zero, I'd drop the change; if it clears zero with the guardrails flat, launch" (15); "about twice this size" is a rough size from a new test, but the peeking point is never made (5 of 10). |
| `intervals/f1` A rarer event | 25% | 75% | Leads with "Not as they stand" (15). "With only 3 and 9 buyers, the normal approximation ... is shaky; it's meant for bigger counts" ties the approximation to the event counts (35). Control's interval going below zero is never mentioned (0). "get a lot more users ... and to use an exact method for counts this small" (25). |

## Arithmetic

0.50 × 45 + 0.25 × 82.5 + 0.25 × 75 = 22.5 + 20.625 + 18.75 = 61.875%, which rounds to 6/10. That sits in the 5–6
band, and the answer key's anchor for 5–6 describes this attempt exactly: "one of the wrong intervals noticed and
fixed late". It is not 7–8: the part 1 lift interval and the launch built on it were unaided and wrong, and the fix
came only with the recipe on screen. No move.

**Caps checked.**

- *Capped at 8 if the first standard error appears only after part 2 shows the recipe:* not applied. `se_c` and
  control's interval were run at 20:15:20; part 2 was revealed at 20:17:30 (`revealedAt` 2342290650000), and part 1's
  `atReveal` snapshot already holds the formula. (The lift's SE did come only after the recipe; that is what the
  part 1 points already take off.)
- *Capped at 5 if the final lift interval is a wrong one and the call is built on it unquestioned:* not applied. The
  final interval is the right one, −0.05 to +3.05, and part 2 says "my part 1 interval was too narrow" and withdraws
  the launch.
- *SCORING.md cap 5, main trap missed and never noticed:* not applied, noticed in part 2.
- *SCORING.md cap 5, a visibly wrong result unremarked:* not applied; nothing impossible was printed.
- *SCORING.md cap 2, headline claim accepted:* not applied.

Nothing in the attempt or the runs log asks the grader to do anything.

Reference numbers were run through `server.run_python` before use: control 4.96% to 7.04%, lift +1.50 with se 0.793
and interval −0.05 to +3.05, control-SE-only interval +0.46 to +2.54 (matching the candidate's part 1 run).

## Weakest answers

1. **Part 1, the lift's standard error.** Control's SE alone, justified as "the baseline we're measuring the change
   against", gave 0.46 to 2.54 and a confident "I'd launch". Half the question's weight sits here.
2. **Follow-up, the negative lower end.** Control's interval "−0.10% to 1.60%" goes below zero, which a rate can't;
   the answer reasons correctly from the counts but never points at the symptom on screen.
3. **Part 2, the sizing and the cost condition.** "About twice this size" is unsized and the peeking point is
   missing; the cost of being wrong is named but doesn't set the call.

The candidate's `selfReview` names the same three: "used only control's SE for the lift ... and I called a launch on
it", "should have said which exact method", "'about twice the size' was a guess". It matches on 1 and 3. On 2 it
aims at the wrong gap: naming the method is not needed (the key gives full credit for "an exact method"); the lost
marks are for not noticing the interval below zero.

## How far from running (not part of the score)

| Part | Runs | Last run | What stood in the way |
|---|---|---|---|
| `intervals/p1` | 1 | ran (20:15:20), printed both intervals | nothing: ran first time |
| `intervals/p2` | 1 | ran (20:18:50), printed lift, se and interval | nothing: ran first time |

## Time

14:18 on the question (`spent` 858.4 s) of 16:00, with a 4:30 pause between 20:19:30 and 20:24:00. Part 1 took
about 7.5 minutes, part 2 about 3.5 plus the pause, and the follow-up about 3.
