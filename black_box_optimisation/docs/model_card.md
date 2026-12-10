# Model Card: My Black Box Optimisation Approach

**Student:** Avi Thakur | **Cohort:** IMP-PCMLAI-26-06
**Last updated:** 10 December 2026, after the Week 9 outputs, with the Week 10 inputs chosen

This card follows the framework from Mini-lesson 21.2. The "model" here is not one trained model. It is a weekly decision process that uses surrogate models, simple curves and controlled tests.

## Overview

* **Name:** Evidence first weekly search.
* **Type:** Bayesian optimisation with a surrogate model, plus designed experiments where no surrogate can be trusted.
* **Version:** 10. I count one version per round, because the method changed several times. The main changes were in Weeks 7, 8 and 10.
* **Task:** find the input that gives the highest output for each of eight unknown functions, with one query per function per week.
* **Data:** the course starting data and my weekly results, described in `docs/datasheet.md`.

## Intended use

**Suitable for**

* Choosing the next query point for each function in this capstone.
* Explaining each weekly choice to a reader, with its reason and the evidence behind it.
* Other problems where each test is expensive, there are only a few dozen points, and a slow, well explained search is better than a fast one.

**To be avoided**

* Problems with many cheap evaluations, where a standard optimiser would be faster.
* Any use without new testing, because every rule here was tuned on these eight functions.
* Problems where two inputs must move together to improve, unless a person checks for that (see limitations).

## Details: how the strategy evolved over ten rounds

**Week 1.** I sent the best starting point of each function again. This gave one repeated reading per function and showed that F2 is noisy.

**Weeks 2 to 7.** I fitted one Gaussian Process per function (ARD Matern kernel with one length scale per input, bounded to 0.05 to 3.0, plus a white noise term). I chose raw or rank outputs per function by leave one out Spearman correlation. I compared the Expected Improvement point with a pure exploit point and with points in a small box around the best input, then chose by judgement. Where the raw numbers showed a clear trend I fitted a simple curve: F1 along a line from Week 4, F4 along a line in Week 6 and F5 along x1 in Week 7. In Week 7 I compared the Matern 2.5 kernel with the rougher Matern 1.5 kernel and chose a kernel per function.

**Weeks 8 and 9.** I found that leave one out scores were too good, because they let a model see later weeks when it predicts an earlier one. I switched to an honest week by week test: train only on the starting data and earlier weeks, then predict the next week. I tested eleven surrogate models this way: four Gaussian Process kernels, Random Forest, Extra Trees, Gradient Boosting, Support Vector Regression, nearest neighbours, a neural network and polynomial ridge regression. Most did worse than random, so I used a model only where it passed, and one input tests or trend curves elsewhere.

**Week 10.** Until now I picked inputs first and checked them afterwards, and each check found a problem. I wrote the checks into `scripts/weekly_review.py` and now run it before choosing. It changed three of my first picks. The decision order is:

1. If a clean one input comparison shows a real gain (larger than the noise), follow it with a similar step.
2. If that trend is running out, move an input that has never been tested near the best point.
3. If there is no trend and no model passes the honest test, test a blind spot.
4. If the function is noisy and the target is out of reach, read again the good point I know least about.
5. If nothing is left, say so and do not invent a reason.

Every candidate is then checked with `scripts/check_query.py` for format and range, and against results I already have.

## Performance

**Metrics.** I use three measures: the best output found for each function, the change from the best starting value, and the honest week by week rank correlation (Spearman) between each model's predictions and the real weekly outputs.

| Function | Starting best | Best so far | Week found |
|---|---|---|---|
| F1 | 7.71e-16 | 2.71e-05 | 9 |
| F2 | 0.6112 | 0.6965 | 1 |
| F3 | -0.0348 | -0.013712 | 9 |
| F4 | -4.0255 | 0.7055 | 8 |
| F5 | 1088.86 | 8662.41 | 8 |
| F6 | -0.7143 | -0.3409 | 9 |
| F7 | 1.3650 | 2.1737 | 9 |
| F8 | 9.5985 | 9.95000 | 9 |

All eight functions improved on their starting best. F5 is about eight times its starting value. F2 is the weakest result: its only gain came from a repeat of the same point in Week 1, which is within its noise.

**Honest test after Week 9** (eight weeks per function, average over the eight functions): Random Forest +0.41, Extra Trees +0.33, nearest neighbours +0.26, Gradient Boosting +0.12. The Gaussian Processes score from +0.06 (Rational Quadratic) down to -0.21 (Matern 2.5 and RBF), and the neural network is lowest at -0.26. On F5 every model scores below zero, so no model is trusted there. Leave one out scores were about 0.6 to 0.8, which is why I stopped relying on that test.

## Assumptions and limitations

**Assumptions**

* **The noise is the same everywhere.** I set one noise value per function, mostly from one pair of readings, and judge every gain against it. If the true noise is larger, some trends I followed are not real.
* **Inputs act mostly on their own.** One input tests assume this. If two inputs interact, a one input test can mislead.
* **The best area found early is the right one.** Most of my queries refine that area.

**Constraints**

* One query per function per week, 13 in total.
* Very little data. With nine weekly points per function, one unusual point can move a test score a lot.
* Inputs must lie between 0 and 0.999999, so the method cannot look past the edges. F5 reached the upper edge on every input.

**Failure modes**

* **Missed diagonals.** If a function improves only when two inputs move together, my method shows each input as already at its best.
* **Trees cannot go higher.** Random Forest and Extra Trees cannot predict above the highest value they have seen, so on a rising trend they never suggest a bigger step.
* **Zero uncertainty.** A candidate with almost no predicted spread will repeat a known value and waste a week.
* **Smooth kernels miss sharp features.** F1 spans many orders of magnitude and changes sign, and F4 has a very narrow top. A Gaussian Process misreads both.
* **Blind spots.** On F8, seven of eight inputs have never moved near the best point, so a better region could exist and my data would not show it.

## Ethical considerations

The functions stand for real tasks such as drug side effects and chemical yield. In a real setting each query would cost money or time, and some could carry risk. Transparency matters here in two ways.

* **Reproducibility.** Every input, output and reason is in `data/submissions.json`, the scripts use fixed random seeds, and the noise values are in `src/common.py`. A reader can rerun my tests and see the same numbers.
* **Real world adaptation.** Because each rule and its reason is written down, another team can see which parts depend on these eight functions (the noise values, the kernel choice per function) and replace them for their own problem instead of copying them blindly.

Writing the reasons down also protects against my own bias. In Week 10 the written checks showed that a gain I had called real was smaller than the noise.

## Is this card detailed enough?

I think the current structure is enough for a reader to follow and repeat my method, because each weekly file in `weeks/` holds the full detail behind every choice. Adding more detail here would repeat those files. The one addition that would help is a short table of which rule from the decision order chose each Week 10 point, and I plan to add it when the Week 10 outputs arrive.
