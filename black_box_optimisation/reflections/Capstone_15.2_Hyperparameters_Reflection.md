# Required capstone component 15.2: Hyperparameters in my neural network surrogate

In 15.1 I trained a small neural network surrogate on the data behind my Week 4 query. Here I changed one hyperparameter at a time from that baseline (one hidden layer of 16 tanh units, LBFGS (Limited memory Broyden Fletcher Goldfarb Shanno) solver, L2 penalty alpha 0.01). I tested F4 (sharp peak), F7 (curved, 6D) and F8 (close to linear, 8D). For each setting I trained 5 networks with different random seeds and measured two things: leave one out Spearman (ranking skill, higher is better) and seed disagreement (how much the 5 networks differ, lower is more stable).

## 1. Hyperparameter effects

| Change from baseline | F4 | F7 | F8 |
|---|---|---|---|
| Baseline | 0.93 (0.12) | 0.83 (0.10) | 0.98 (0.06) |
| Adam, learning rate 0.001 | 0.51 (0.03) | 0.39 (0.39) | 0.89 (0.05) |
| Adam, learning rate 0.01 | 0.89 (0.23) | 0.48 (0.12) | 0.91 (0.05) |
| Adam, learning rate 0.1 | 0.89 (0.30) | 0.53 (0.19) | 0.92 (0.13) |
| alpha 0.0001 (weak penalty) | 0.97 (0.25) | 0.69 (0.38) | 0.94 (0.15) |
| alpha 1 (strong penalty) | 0.51 (0.00) | 0.47 (0.00) | 0.92 (0.00) |
| Width 4 | 0.89 (0.28) | 0.82 (0.35) | 0.96 (0.15) |
| Width 64 | 0.94 (0.12) | 0.80 (0.12) | 0.98 (0.06) |
| ReLU (Rectified Linear Unit) | 0.92 (0.30) | 0.69 (0.37) | 0.97 (0.15) |

Spearman first, seed disagreement in brackets.

- **Learning rate (convergence).** With Adam at 0.001, the loss fell so slowly that training stopped before the network learned the F4 peak. At 0.1, the seeds disagreed more on every function. On so few points, the LBFGS solver beat Adam at every learning rate.
- **L2 penalty (stability).** A strong penalty made all 5 networks identical but flattened the curve, so F4 fell to 0.51. A weak penalty gave the best F4 score (0.97) but doubled the seed disagreement, and it overfitted F7 (0.69). Accuracy and stability pull against each other.
- **Capacity.** Width 4 was too small and unstable. Width 64 gave almost no gain.
- **Activation.** ReLU was less stable than tanh on all three functions.

F8 scored between 0.89 and 0.98 under every setting. Hyperparameters matter most when the function is curved and the data are few.

## 2. Discrete vs continuous

- **Continuous:** learning rate and L2 penalty. Both work across a very wide range, so I test them on a log scale (0.001, 0.01, 0.1).
- **Discrete:** hidden layer width, number of layers, batch size and number of epochs. These take whole numbers, so a small grid of sensible values works.
- **Categorical:** activation (tanh or ReLU) and solver (Adam or LBFGS). These have no order, so I try each one.

The type sets the tuning method. A GP (Gaussian Process) with Expected Improvement suits continuous settings, because nearby values give similar results. Discrete and categorical settings need a grid, or rounding of a continuous suggestion. My one at a time test also misses interactions. For example, a wider network may need a stronger penalty.

## 3. Application to the capstone

This changes three decisions:

1. I keep the baseline network, because it scored best or close to best on all three functions. On F7 it ranked points better than my GP (0.83 against 0.75).
2. I always use an ensemble, and I read seed disagreement as a rough sign of how unsure the model is. Where the seeds disagree, I do not trust the network gradient, and I take a smaller step.
3. I do not tune the network on the same few points I use to judge it, because a search over many settings would overfit that score.

Could my BBO (Black Box Optimisation) approach tune the network directly? Yes. The leave one out score is itself a black box: the inputs are log learning rate, log alpha and width, and each test is expensive. My GP with Expected Improvement could search it in about 15 trials. F7 and F8 are described as exactly this kind of problem.
