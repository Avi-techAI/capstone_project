# Required capstone component 18.1: Week 7 reflection

**Week 7: tuning my models, and where they still got it wrong**

## 1. Which hyperparameters I tuned, and why

I gave priority to the hyperparameters of my Gaussian Process (GP) models that change where my next query goes.

- **Kernel family.** Until Week 6 I used a smooth Matern 2.5 kernel for every function. In Week 7 I also tried the rougher Matern 1.5, which allows sharper bends, because the smooth kernel predicted only 0.565 at my narrow F4 top, which really gave 0.672.
- **Output transform.** Raw or rank outputs, chosen for each function.
- **Length scales and noise.** The GP fits these itself by maximum likelihood, within bounds I set (0.05 to 3.0).
- **Search box size.** How far a local query may move from the best point.

## 2. How tuning changed my query strategy

Now each function gets the kernel and transform with the best leave one out Spearman score. Matern 1.5 scored equal or better on all eight, with large gains on F4 (0.99 against 0.93), F6 (0.89 against 0.82) and F5 (0.89 against 0.85). Checking every point under both kernels changed three of my eight points (F3, F6 and F8).

Better tuned models did not make me stop exploring. I still used F2 to explore an empty gap in x1, since one more reading near the best could not beat the noise.

## 3. Tuning methods and trade offs

- **Small grid search.** Two kernels times two transforms gave four options per function. It is simple to explain, but it only tests the options I list.
- **Automatic fitting.** Length scales and noise come from maximum likelihood. This is objective, but with few points it can hit its bounds.
- **Manual adjustment.** I set box and step sizes by hand each week. This uses what I know, but it is harder to defend.

I did not use Hyperband. It stops weak settings early in a long training run, but each of my queries is one evaluation with nothing to stop early.

## 4. Limitations at 16 points

- **Irrelevant features.** ARD (Automatic Relevance Determination) length scales reached the upper bound of 3.0 for F2 x2 and F7 x3, so those inputs hardly matter.
- **Bounds that hide signal.** F5 x1 also sat at 3.0, so the GP smoothed away a rise that the real results showed. A simple curve predicted 5150 at x1 = 0.75, against 4866 from Matern 1.5. The real result was 5652.15, a new best and up 20.8%.
- **Overconfidence.** Matern 1.5 gave the F4 step across the line a 94% chance of a gain and predicted 0.719, but the result was 0.631. A better score in testing did not make every prediction right.
- **Diminishing returns.** F8 moved from 9.9453 to 9.9461, so it is nearly finished.
- **Noisy validation.** With 16 to 46 points, the test score itself is noisy, so a large grid would overfit the test.

## 5. Applying tuning to larger problems

With more data, I would tune more choices together with random search or Bayesian optimisation in place of a hand grid. For larger models such as neural networks, Hyperband becomes useful, because a poor setting can be stopped after a few epochs. I would also score each model only on weeks it has not seen, since leave one out testing lets later points inform earlier ones.

## 6. Thinking like a practitioner

Real projects also have small, noisy and incomplete data. Week 7 taught me three habits:

- tune only the few settings that the evidence shows matter
- compare each prediction with the real result every week. In Week 7 the F1 curve predicted 0.000014 and gave 0.000017, about three times the old best, while F4 missed.
- trust the real results over a well tuned model when the two disagree

Tuning made my models better, but it did not make them right every time. In the end, the real results decide.
