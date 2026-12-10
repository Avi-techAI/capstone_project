# Black Box Capstone: Week 10 Progress

**Cohort:** IMP-PCMLAI-26-06 | **Student:** Avi Thakur
**Course:** Imperial College London Professional Certificate in ML and AI
**Module:** 21  (capstone Week 10 runs with Module 21)
**Status:** I have chosen my Week 10 inputs but I have not submitted them yet. I will record the outputs in section 8 when the portal replies.

---

## 1. My Week 9 results

| Function | Dim | Week 9 input | Week 9 output | Best before | New best? |
|---|---|---|---|---|---|
| F1 | 2 | `0.689353-0.670647` | 2.71e-05 | 1.70e-05 | Yes |
| F2 | 2 | `0.690000-0.330000` | 0.6757 | 0.6965 | No |
| F3 | 3 | `0.850000-0.690000-0.392000` | -0.013712 | -0.013970 | Yes, but inside the noise |
| F4 | 4 | `0.419463-0.334000-0.362835-0.424274` | 0.3934 | 0.7055 | No |
| F5 | 4 | `0.999999-0.999999-0.950000-0.999999` | 7786.32 | 8662.41 | No |
| F6 | 5 | `0.470000-0.315000-0.565000-0.830000-0.000000` | -0.3409 | -0.4142 | Yes |
| F7 | 6 | `0.000000-0.200000-0.680000-0.248000-0.340000-0.802000` | 2.1737 | 2.1315 | Yes |
| F8 | 8 | `0.139900-0.110000-0.167900-0.009900-0.999999-0.504000-0.217800-0.520900` | 9.95000 | 9.94614 | Yes |

## 2. My best result so far

| Function | Best so far | Week found | Starting data |
|---|---|---|---|
| F1 | 2.71e-05 | 9 | 7.71e-16 |
| F2 | 0.6965 | 1 | 0.6112 |
| F3 | -0.013712 | 9 | -0.0348 |
| F4 | 0.7055 | 8 | -4.0255 |
| F5 | 8662.41 | 8 | 1088.86 |
| F6 | -0.3409 | 9 | -0.7143 |
| F7 | 2.1737 | 9 | 1.3650 |
| F8 | 9.95000 | 9 | 9.5985 |

Five of eight improved in Week 9. F5 is now eight times its starting value and F1 has risen by eleven orders of magnitude.

## 3. What I learned about each function

**F1.** The step worked again. Lowering x1 and x2 together took the output from 1.70e-05 to 2.71e-05. Every one of my best F1 points sits on the same line, and the output keeps rising as x1 plus x2 falls: 1.3790 gives 5.66e-06, 1.3719 gives 1.40e-05, 1.3702 gives 1.70e-05 and 1.3600 gives 2.71e-05. Week 5 at 1.3370 was negative, so the sign changes somewhere between 1.3370 and 1.3600. My Week 8 guess of 1.3698 was wrong, because 1.3600 came back positive.

**F2.** The new point gave 0.6757, below the 0.6965 best but above the 0.653 average of the best point. With noise of 0.043 those two are not far enough apart to separate. F2 has not improved since Week 1 and I now think 0.6965 was a lucky reading rather than a better place.

**F3.** The output moved from -0.013970 to -0.013712, a gain of 0.00026. The noise is 0.0015, so that gain is 0.1 of one standard deviation. It counts as a new best on paper but it is not evidence of anything. More useful is that the x3 trend is running out: the step from 0.376 to 0.384 gained 0.0148, and the step from 0.384 to 0.392 gained only 0.0025. The gain shrank six times in one step.

**F4.** Lowering x2 from 0.366 to 0.334 cost 0.31, which is a very large drop for a small move. Everything else was identical, so x2 caused all of it. x2 now reads 0.334 gives 0.3934, 0.366 gives 0.7055, and about 0.42 gives 0.63 to 0.67. It is steep below 0.366 and gentle above, so the top sits just above 0.366.

**F5.** Lowering x3 from the boundary to 0.95 cost 876. Together with the x1 sweep, that says the corner is where F5 wants to be.

**F6.** This was the week's best result. Changing x1 alone from 0.585 to 0.47 gained 0.073, which is 3.4 times the noise, and it broke a plateau that had held for five weeks.

**F7.** Lowering x5 from 0.355 to 0.340 gained 0.042. F7 has no noise, so that gain is certain. Together with Week 8, where x5 of 0.50 cost 0.81, the direction is clear.

**F8.** Raising x2 from 0.0761 to 0.110 gained 0.0039 with everything else identical. Small, but F8 has no noise so it is real.

## 4. How I chose the Week 10 inputs

I changed how I work this week, not just what I chose.

**The problem.** For several weeks I picked inputs first and then found gaps when I checked them afterwards. Each check found something: a gain that was really noise, a trend that had run out, an input I had never tested. The gaps were real, but finding them after the fact is the wrong order.

**What I did about it.** I wrote the checks into a script, `scripts/weekly_review.py`, and now run it before choosing anything. For each function it reports four things I had been doing inconsistently:

1. Every pair of runs that differ in exactly one input, so the cause of a change is known.
2. Whether each gain is bigger than the noise. Anything under about two standard deviations is not evidence.
3. Whether a trend is speeding up or running out.
4. Which inputs have never been moved near the best point. Those are blind spots, not confirmed settings.

For the noisy functions it also reports the chance that a fresh reading at each point beats the current target.

Then I decide in a fixed order: follow a real trend, or switch inputs if the trend is running out, or test a blind spot, or reread the least certain point, or admit there is nothing left.

**What the briefing changed.** Three of my first choices were wrong and the script caught all three before I sent anything.

For F3 I was about to take another x3 step. The briefing showed that step would land below the noise, so I switched to x2, which has never been tried below 0.69.

For F4 I was going to move all four inputs at once, which would not have told me which one mattered. The briefing showed x2 is the only input with a clean comparison, and it dominates, so I moved x2 alone.

For F5 I had written that the corner is maxed out. The briefing showed that x1 has been tested at five values below the boundary and x3 at one, but x2 and x4 have never been tested below it. My claim rested on half the inputs.

**A note on uncertainty helping.** F2 taught me something I had backwards. I first chose to repeat the all time best point, thinking that was the best shot at a lucky reading. It is the worse choice. That point has three readings averaging 0.653, so its mean is pinned below the target, giving about a 19% chance. The Week 9 point has a single reading of 0.6757, so it is far less certain, and that gives about 37%. When you only need one high reading, knowing less about a point is an advantage.

## 5. My Week 10 inputs

| Function | Dim | My input | Rule used | Confidence |
|---|---|---|---|---|
| F1 | 2 | `0.685206-0.664594` | Follow the trend | Moderate |
| F2 | 2 | `0.690000-0.330000` | Reread the least certain point | Low |
| F3 | 3 | `0.850000-0.650000-0.392000` | Trend running out, switch input | Moderate |
| F4 | 4 | `0.419463-0.380000-0.362835-0.424274` | Follow the trend | Moderate |
| F5 | 4 | `0.999999-0.950000-0.999999-0.999999` | Test a blind spot | Low |
| F6 | 5 | `0.360000-0.315000-0.565000-0.830000-0.000000` | Follow the trend | High |
| F7 | 6 | `0.000000-0.200000-0.680000-0.248000-0.320000-0.802000` | Follow the trend | High |
| F8 | 8 | `0.139900-0.145000-0.167900-0.009900-0.999999-0.504000-0.217800-0.520900` | Follow the trend | Moderate |

Six of the eight move one input and hold the rest, so if they move I will know exactly what caused it.

### Why I chose each input

**F1 (moderate).** This repeats the exact step that worked. Week 7 to Week 9 moved by -0.004147 in x1 and -0.006053 in x2, and the output rose from 1.70e-05 to 2.71e-05. This takes one more step of the same size and direction. It lands at x1 plus x2 of 1.3498, above the 1.3370 where the output was last negative, but the sign changes somewhere in between so this could cross it. If it does I lose nothing, and the range holding the sign change halves.

**F2 (low).** A deliberate reread of the Week 9 point, not the all time best. See section 4 for why the less certain point is the better bet. About a 37% chance of beating 0.6965.

**F3 (moderate).** Switching from x3 to x2. The x3 gains went 0.0148 then 0.0025, so another step would be lost in the noise. x2 below 0.69 has never been tried. The reason to think lower x2 helps comes from Weeks 4 and 6: Week 4 had the worse x3 yet beat Week 6 by 0.011, and the only other difference was x2 at 0.66 instead of 0.70. x1 stays at 0.85 but does not matter, since 0.615 and 0.85 gave -0.01661 and -0.01650, a gap well inside the noise.

**F4 (moderate).** One input, not four. x2 is the only input with a clean comparison and it dominates. The top sits just above 0.366, so I am testing 0.380.

**F5 (low).** Testing x2 at 0.95, which has never been moved below the boundary while the others were at it. Lowering x3 cost 876, so this will probably cost something similar, but it has better odds than a random far point and it closes a real gap in what I know. The 8662.41 is banked either way.

**F6 (high).** The strongest signal of the week. Week 9 moved x1 alone and gained 3.4 times the noise. This takes the same size step again, to 0.36.

**F7 (high).** F7 has no noise, so every reading is exact. x5 of 0.50 gives 1.320, 0.355 gives 2.1315 and 0.340 gives 2.1737. Moving x5 alone to 0.320.

**F8 (moderate).** F8 has no noise either. x2 of 0.0761 gives 9.94614 and 0.110 gives 9.95000. Moving x2 alone to 0.145. x5 stays on the boundary, which all five best runs share.

## 6. What I am not sure about

F1 could cross the sign change and come back negative. F2 is a coin flip at about 37% and there is no real optimisation left in it. F3 rests on a comparison between two runs that differ in two inputs, so it is weaker evidence than a clean single input pair. F5 will probably lose value, and I am spending the week on it to close a gap rather than to score. The briefing also showed that F8 has seven inputs never moved near its best point and F7 has four. Those are blind spots. The trends I am following on both are real but narrow, and if they run out in Week 11 the blind spots are where I go next.

## 7. My next steps

1. I will submit these and record the outputs in section 8.
2. I will add the Week 10 outputs to `submissions.json` and run `scripts/weekly_review.py` again before choosing Week 11.
3. For F6 and F7, if the steps keep working I will take one more each. If they stop, I will move to the blind spots the briefing listed.
4. For F3, if lower x2 helps I will keep moving it. If it does not, I will treat F3 as finished near -0.0137.
5. For F4, if x2 of 0.380 beats 0.7055 the top is above 0.366 and I will go further. If not, the top is at or just below 0.366.
6. For F5, if x2 at 0.95 loses value I will test x4 next, and after that I will accept the corner as final.
7. With three weeks left after this one, I will stop testing and spend the last weeks on the best point I know for each function.

## 8. Week 10 outputs

| Function | Output received | Better than best so far? | New best |
|---|---|---|---|
| F1 | | | |
| F2 | | | |
| F3 | | | |
| F4 | | | |
| F5 | | | |
| F6 | | | |
| F7 | | | |
| F8 | | | |
