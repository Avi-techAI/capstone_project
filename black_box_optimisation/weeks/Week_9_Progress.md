# Black Box Capstone: Week 9 Progress

**Cohort:** IMP-PCMLAI-26-06 | **Student:** Avi Thakur
**Course:** Imperial College London Professional Certificate in ML and AI
**Module:** 20  (capstone Week 9 runs with Module 20)
**Status:** I have chosen my Week 9 inputs but I have not submitted them yet. I will record the outputs in section 8 when the portal replies.

---

## 1. My Week 8 results

| Function | Dim | Week 8 input | Week 8 output | Best before | New best? |
|---|---|---|---|---|---|
| F1 | 2 | `0.694334-0.677534` | 1.40e-05 | 1.70e-05 (W7) | No |
| F2 | 2 | `0.681927-0.903578` | 0.6140 | 0.6965 (W1) | No |
| F3 | 3 | `0.850000-0.700000-0.392000` | -0.0140 | -0.0165 (W5) | Yes, up 0.0025 |
| F4 | 4 | `0.419463-0.366077-0.362835-0.424274` | 0.7055 | 0.6716 (W6) | Yes, up 5.0% |
| F5 | 4 | `0.999999-0.999999-0.999999-0.999999` | 8662.41 | 5652.15 (W7) | Yes, up 53.3% |
| F6 | 5 | `0.018002-0.003128-0.015123-0.024853-0.043382` | -2.1532 | -0.4142 (W4) | No |
| F7 | 6 | `0.000000-0.200000-0.680000-0.248000-0.500000-0.802000` | 1.3203 | 2.1315 (W6) | No |
| F8 | 8 | `0.120505-0.004041-0.160075-0.000000-0.999999-0.533357-0.199373-0.515334` | 9.93081 | 9.94614 (W7) | No |

## 2. My best result so far

| Function | Best so far | Week found | Starting data |
|---|---|---|---|
| F1 | 1.70e-05 | 7 | 7.71e-16 |
| F2 | 0.6965 | 1 | 0.6112 |
| F3 | -0.0140 | 8 | -0.0348 |
| F4 | 0.7055 | 8 | -4.0255 |
| F5 | 8662.41 | 8 | 1088.86 |
| F6 | -0.4142 | 4 | -0.7143 |
| F7 | 2.1315 | 6 | 1.3650 |
| F8 | 9.94614 | 7 | 9.5985 |

Three of eight improved. The three that improved were the one input test on F3, the Random Forest point on F4 and the trend on F5. The F1 curve, the far point on F6, the x5 test on F7 and the Random Forest point on F8 did not.

## 3. What I learned about each function

**F1.** The output fell from 1.70e-05 to 1.40e-05, so my curve was wrong. It had put the top at x1 plus x2 of 1.3719, and it promised up to 2.5 times the best. With x1 plus x2 as the position, my three closest positive points are now 1.70e-05 at 1.3702, 1.40e-05 at 1.3719 and 5.66e-06 at 1.3790. The output keeps falling as x1 plus x2 grows, so the top must sit below 1.3702, on the side of the negative Week 5 point (1.3370). Last week I wrote that the sign flips at about 1.3698. My data only shows that it flips somewhere between 1.3370 and 1.3702.

**F2.** The model point gave 0.6140. My three readings of the best point are 0.6112, 0.6965 and 0.6517, which average 0.653, so 0.6140 is inside the noise of 0.043. The models were right about the area but the noise hides any small gain there.

**F3.** Moving x3 alone from 0.384 to 0.392 gave -0.0140, a new best. The gain of 0.0025 is close to twice the noise of 0.0014, so I believe it. A curve through x3 of 0.376, 0.384 and 0.392 puts the top in x3 at about 0.390 with a value of about -0.0134, so x3 is now close to its best. The same curve also explains Week 7. At x3 of 0.38625 it predicts -0.0145 with x2 at 0.700. Week 7 had x2 at 0.715 and gave -0.0221, so the higher x2 cost about 0.0076.

**F4.** Random Forest gave 0.7055, a new best. Its point moved x2 from 0.4217 to 0.3661 and left the other three inputs within 0.0031 of Week 6. So x2 was not as fixed as my close cluster made it look.

**F5.** With all four inputs on the upper edge F5 gave 8662.41, 53.3% above Week 7. The run of x1 values now gives 4441, 4443, 4474, 4678, 5652 and 8662. F5 is now 8.0 times its starting value. No input can go higher, so the corner is the top along every input I have moved.

**F6.** The far point gave -2.1532, much worse than the -0.4142 best. That area is empty, as I expected. My five best F6 points are still between -0.4142 and -0.4396.

**F7.** Moving x5 alone from 0.355 to 0.500 gave 1.3203, a drop of 0.81. So x5 matters a lot, even though it had barely moved near the top. The top in x5 is at 0.355 or lower.

**F8.** The Random Forest point gave 9.93081, 0.0153 below the best. Its point set x2 to 0.004. My two weakest runs near the top both have a very low x2: 9.925 at 0 and 9.931 at 0.004. My four best runs have x2 between 0.056 and 0.080.

## 4. How I chose the Week 9 inputs

I kept the Week 8 method: for each function I first check which models pass the honest test, then decide between a model, a one input test or a trend.

**I ran the honest test again with seven weeks.** For each week from Week 2 to Week 8 I train only on the starting data and the weeks before it, then predict that week. The score is the rank correlation between the predictions and the real outputs, where 1 is a perfect order and negative means the order is backwards. This week I added the Matern 1.5 kernel next to Matern 2.5, so I can choose the kernel per function on the honest test as well.

| Function | GP Matern 2.5 | GP Matern 1.5 | Random Forest | Extra Trees | Best model | Usable? |
|---|---|---|---|---|---|---|
| F1 | 0.39 | 0.39 | 0.54 | 0.82 | Extra Trees 0.82 | Yes |
| F2 | 0.61 | 0.61 | 0.93 | 0.89 | Random Forest 0.93 | Yes |
| F3 | -0.64 | -0.61 | -0.11 | -0.32 | Random Forest -0.11 | No |
| F4 | -0.79 | -0.75 | 0.71 | -0.07 | Random Forest 0.71 | Random Forest only |
| F5 | -0.68 | -0.64 | -0.82 | -0.61 | GP Rational Quadratic -0.18 | No |
| F6 | 0.11 | 0.11 | -0.11 | 0.29 | Support Vector Regression 0.68 | Weak |
| F7 | 0.25 | 0.46 | 0.79 | 0.64 | Random Forest and GP Rational Quadratic 0.79 | Yes |
| F8 | -0.14 | -0.14 | 0.75 | 0.64 | Random Forest 0.75 | Random Forest only |

Averaged over all eight, Random Forest is still the best at 0.33, then Extra Trees at 0.29. Matern 1.5 scores -0.07 and Matern 2.5 scores -0.11. Matern 1.5 is equal or better than Matern 2.5 on all eight functions, and clearly better only on F7 (0.46 against 0.25). That matches what I found with leave one out testing in Week 7, so where I use a Gaussian Process I use Matern 1.5.

Two scores moved for a reason I should state. F6 went up mostly because the Week 8 far point was so bad that every model could rank it last. Before that point Support Vector Regression scored 0.49. F1 went down for the Gaussian Processes (0.60 to 0.39) because they did not see the Week 8 drop coming.

**I checked every Week 9 point under both kernels.** For each point I compared the Matern 1.5 and Matern 2.5 predictions with what each kernel predicts at my current best point.

| Function | Matern 1.5 | Matern 2.5 | Do they agree? |
|---|---|---|---|
| F1 | Lower than the best | Lower than the best | Yes, but both score only 0.39 on F1 and I use a curve instead |
| F2 | Lower, about 0.57, but with a range that reaches above my best | Lower, about 0.58, with the same wide range | Yes |
| F3 | About equal | About equal | Yes |
| F4 | Lower | Lower | Yes, but both fail the honest test on F4 |
| F5 | Lower, about 8570 | Lower, about 8580 | Yes |
| F6 | Lower | Lower | Yes |
| F7 | About equal | About equal | Yes |
| F8 | Slightly higher | Slightly higher | Yes |

The two kernels agree on all eight points. Where both predict a lower value than my best point, the point is either a deliberate test or on a function where they score poorly on the honest test.

**What I changed this week.** Six of my eight points are one input tests (F3, F4, F5, F6, F7, F8). Each one moves a single input from my best point, so whatever the output does, I know which input caused it. My best so far is kept whatever a test returns, so a test that falls costs me nothing on the best values.

## 5. My Week 9 inputs

| Function | Dim | My input | How I chose it | Explore or exploit | Confidence |
|---|---|---|---|---|---|
| F1 | 2 | `0.689353-0.670647` | Curve fitted to the raw numbers | Exploit | Low to moderate |
| F2 | 2 | `0.690000-0.330000` | Gap on the good ridge, chosen with both kernels | Explore | Low |
| F3 | 3 | `0.850000-0.690000-0.392000` | One input test on x2 | Exploit | Moderate |
| F4 | 4 | `0.419463-0.334000-0.362835-0.424274` | One input test on x2, following the Week 8 gain | Exploit | Moderate |
| F5 | 4 | `0.999999-0.999999-0.950000-0.999999` | One input test on x3 | Test of the corner | High that it falls |
| F6 | 5 | `0.470000-0.315000-0.565000-0.830000-0.000000` | One input test on x1, guided by two models | Explore near the best | Low |
| F7 | 6 | `0.000000-0.200000-0.680000-0.248000-0.340000-0.802000` | One input test on x5 | Exploit | Moderate |
| F8 | 8 | `0.139900-0.110000-0.167900-0.009900-0.999999-0.504000-0.217800-0.520900` | One input test on x2 | Exploit | Moderate |

I checked that all eight differ from points I have already sent. The closest is the F1 point, 0.0073 from Week 7.

### Why I chose each input

**F1 (low to moderate).** I fitted a curve that can change sign, y = A(t minus t0)exp(minus b t), where t is x1 plus x2. Fitted to my three closest positive points alone, it predicts the Week 5 point at -2.2e-03, against a real -1.55e-03. So it gets the sign and the size of a point it never saw. With Week 5 added the fit puts the sign change at about 1.347 and the top at about 1.353. The top is only 0.006 above the sign change, so I stop short at t of 1.360, on the straight line from Week 7 to Week 5. The curve predicts about 2.9 times the best there. Week 8 showed that my last curve was too hopeful, so I treat 2.9 as the most I could get.

**F2 (low).** The models pass the honest test here, and all of them point back to the best point. They all pick a point within 0.08 of it. But three readings there average 0.653 with noise of 0.043, so any small gain near the top would be hidden by the noise. So I explore instead. My first choice was the point furthest from everything I have tried, at x1 of 0.999999 and x2 of 0.315. On a second look, both kernels put even the top of their range there far below my best, so it could teach me little and could not improve. I chose a gap on the good ridge instead. Every run with x1 near 0.70 scored between 0.53 and 0.70, but x2 between 0.124 and 0.56 has never been tried there. The point x1 0.690, x2 0.330 is 0.21 from the nearest F2 point. Both kernels predict about 0.57 to 0.58, and the top of their range reaches above my best, so it is the only explore point with a real chance to improve.

**F3 (moderate).** Models fail here, so I keep the one input method that worked in Week 8. x3 is close to its best, and Week 7 suggests that a higher x2 hurts. So I hold x1 at 0.85 and x3 at 0.392 and move x2 alone down from 0.700 to 0.690.

**F4 (moderate).** Random Forest passes the honest test (0.71) and its Week 8 point gave the new best. My first choice was its new top point again. On a second look, that point was not stable: with a different random seed the Random Forest put its top anywhere with x2 between 0.334 and 0.383, and both Random Forest and Gradient Boosting predict my new point at the same value as Week 8. So the model only tells me to stay near Week 8. The data tells me more: lowering x2 from 0.4217 to 0.3661 gave a gain of 0.034. So I keep x1, x3 and x4 exactly at the Week 8 best and move x2 alone from 0.3661 to 0.3340, a smaller step than last week's 0.0556. This also makes F4 a clean one input test. Both Matern kernels predict a small drop, but both fail the honest test on F4.

**F5 (high that it falls).** F5 is at the corner and no input can go higher. x2 and x4 have already shown a steep loss below the edge: Week 2, with both near 0.96 and x1 at 0.20, gave 3453, against 4441 to 4474 for x1 from 0.08 to 0.30 at the corner of the other three. x3 is the one input I have never moved below the edge near the top. So I lower x3 alone to 0.95. If the output falls, the corner is the top in x3 too and F5 is finished. Both kernels predict about 8570 to 8580, below 8662.

**F6 (low).** F6 is flat around -0.42, and the far point showed the edge is empty. The two models that pass the honest test best here, Support Vector Regression (0.68) and GP Rational Quadratic (0.54), both put x1 near 0.47, lower than any of my five best points (0.549 to 0.650). So I take my Week 4 best and move x1 alone from 0.585 to 0.470. Both of those models predict this point a little above my best point. Both Matern kernels predict it a little below.

**F7 (moderate).** Week 8 showed that x5 of 0.50 is far worse than 0.355. Matern 1.5 is the better kernel on F7, and its top in x5 is at 0.340, with Matern 2.5 close to 0.330. So I hold everything at the Week 6 best and move x5 alone from 0.355 to 0.340. This checks the other side of x5 with a small step, as I did for x3 on F3.

**F8 (moderate).** The Random Forest point failed, so I go back to my Week 7 best. Low x2 values gave my two weakest runs near the top, and both kernels predict a small rise as x2 goes up to about 0.13. So I move x2 alone from 0.0761 to 0.110. I should state that Random Forest and Extra Trees, which pass the honest test on F8, predict a small drop here. Both trees cannot see past x2 of 0.08, the highest value near the top, so they cannot tell me about this step. No input change has the support of all the models, and x2 is the one where my own data shows a clear pattern.

## 6. What I am not sure about

The F1 curve fits four points with three settings, so it fits the data almost exactly and could still be wrong in between, as last week's curve was. To test it I refitted it on each set of three of the four points. Every fit put the sign change between 1.347 and 1.349 and predicted 2.8 to 2.9 times the best at 1.360. I also tried a bell shaped curve, but it could not fit all four points with the right signs. The F1 point lies between a positive and a negative point, so it could come back negative. The honest test now has seven weeks per function, which is still very little, and one very bad point can lift a score, as it did on F6. On F3 I assume that the effects of x2 and x3 add up, which may not hold. Random Forest cannot predict above the highest value it has seen, so on F4 and F8 it tells me where the good area is but not how much better a new point will be. F5 and F6 tests may return worse values, which I accept because they answer a clear question.

## 7. My next steps

1. I will submit these and record the outputs in section 8.
2. I will add the Week 9 outputs to `submissions.json` and run the honest test again with eight weeks.
3. For F1, if the output beats 1.70e-05 I will refit the curve with five points. If it is negative, the sign change is above 1.360 and I will move back towards Week 7.
4. For F3, F7 and F8, if the one input step helps I will take one more step the same way. If it does not, I will test the next input.
5. For F5, if lowering x3 loses value I will stop moving F5 and keep the corner.
6. For F2 and F6, if the new points are poor I will return near the best point and spend fewer weeks on them.
7. With four weeks left after this one, I will shift from tests to exploiting the best point I know for each function in the final weeks.

## 8. Week 9 outputs

| Function | Output received | Better than best so far? | New best |
|---|---|---|---|
| F1 | 2.71309e-05 | Yes | 2.71309e-05 |
| F2 | 0.675652 | No | 0.696508 |
| F3 | -0.0137118 | Yes | -0.0137118 |
| F4 | 0.393359 | No | 0.705452 |
| F5 | 7786.32 | No | 8662.41 |
| F6 | -0.340877 | Yes | -0.340877 |
| F7 | 2.17374 | Yes | 2.17374 |
| F8 | 9.95 | Yes | 9.95 |

Five of eight improved: F1, F3, F6, F7 and F8. F6 was the biggest move, breaking a five week plateau by changing x1 alone. F4 and F5 both fell back, which told me x2 of 0.334 is too low for F4 and that F5 needs x3 at the boundary.
