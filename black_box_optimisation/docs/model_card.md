# Model Card: My Black Box Optimisation Approach

**Student:** Avi Thakur | **Cohort:** IMP-PCMLAI-26-06
**Last updated:** Week 9 inputs chosen, after the Week 8 outputs

This card describes the method I use to choose each week's input points. The "model" here is not one trained model. It is a weekly decision process that uses several surrogate models, simple curves and controlled tests.

## Overview

* **Task:** find the input that gives the highest output for each of eight unknown functions, with one query per function per week.
* **Type:** Bayesian optimisation with a surrogate model, plus designed experiments where the surrogate cannot be trusted.
* **Data:** the course starting data and my weekly results, described in `docs/datasheet.md`.

## Intended use

* Choosing the next query point for each function in this capstone.
* Explaining each weekly choice to a reader, with its reason and the evidence behind it.
* It is not meant for other problems without new testing, because every choice depends on this data and these eight functions.

## How the method works

**Weeks 1 to 7.** I fitted one Gaussian Process per function (ARD Matern kernel with one length scale per input, length scales bounded to 0.05 to 3.0, and a white noise term). I chose raw or rank outputs per function by leave one out Spearman. I compared the Expected Improvement point with a pure exploit point and with points inside a small box around the best input, then made a final choice by judgement. I also fitted simple curves where the raw numbers showed a clear trend: F1 along a line from Week 4, F4 along a line in Week 6 and F5 along x1 in Week 7. In Week 7 I compared the Matern 2.5 kernel with the rougher Matern 1.5 kernel and chose the kernel per function.

**From Week 8.** I tested ten kinds of surrogate model: three Gaussian Process kernels, Random Forest, Extra Trees, Gradient Boosting, Support Vector Regression, nearest neighbours, a neural network and polynomial regression with ridge. In Week 9 I added Matern 1.5 next to Matern 2.5. I score each model with an honest week by week test: for each week, train only on the starting data and the earlier weeks, then predict that week. Then for each function:

1. If a model passes the honest test, I use its predicted value.
2. If no model passes, I run a one input test: I move a single input from the best point, so the result shows what that input does.
3. If the raw results show a clear trend, I follow the trend.
4. If there is nothing left to refine, I pick a point far from everything tried.

Every candidate is checked against results I already have, and any point that contradicts a direct measurement is rejected.

## Performance

| Function | Starting best | Best so far | Week found |
|---|---|---|---|
| F1 | 7.71e-16 | 1.70e-05 | 7 |
| F2 | 0.6112 | 0.6965 | 1 |
| F3 | -0.0348 | -0.0140 | 8 |
| F4 | -4.0255 | 0.7055 | 8 |
| F5 | 1088.86 | 8662.41 | 8 |
| F6 | -0.7143 | -0.4142 | 4 |
| F7 | 1.3650 | 2.1315 | 6 |
| F8 | 9.5985 | 9.94614 | 7 |

Honest week by week test after Week 8 (rank correlation between predicted and real weekly outputs, seven weeks per function): Random Forest averages 0.33 over the eight functions and Extra Trees 0.29. The Gaussian Processes average below zero (Matern 1.5 -0.07, Matern 2.5 -0.11). On F3 and F5 no model passes. Leave one out scores were much higher (about 0.6 to 0.8), but that test lets a model see later weeks when it predicts an earlier one, so I no longer rely on it.

## Assumptions and limitations

* **Very little data.** With seven weekly points per function, one unusual point can move a test score a lot.
* **Trees cannot go higher.** Random Forest and Extra Trees cannot predict above the highest value they have seen, so they show where the good area is but not how much better a new point will be.
* **Noise.** On F2 the noise (about 0.043) is as large as the gains I look for, so small changes there tell me little.
* **Smooth kernels miss sharp features.** F1 changes by many orders of magnitude and changes sign, and F4 has a very narrow top. A Gaussian Process misreads both, which is why I use curves and tests there.
* **One input tests assume the inputs act separately.** If two inputs interact, a one input test can mislead.
* **Edges.** F5 reached the upper edge on every input. The method cannot look beyond the allowed range.

## Ethical and practical considerations

The functions stand for real tasks such as drug side effects or chemical yield. In a real setting each query would cost money or time, and some could carry risk, so the same care applies: test a model honestly before trusting it, state uncertainty, and prefer small controlled tests where a mistake would be costly. All choices and their reasons are recorded week by week so that a reader can repeat or challenge them.
