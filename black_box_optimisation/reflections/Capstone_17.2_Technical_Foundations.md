# Required capstone component 17.2: Documenting the technical foundations

**Grounding my BBO (Black Box Optimisation) strategy in research**

## 1. Main technical justification

My approach is Bayesian optimisation. A Gaussian Process (GP) learns each function from every point so far, and Expected Improvement (EI) picks the next query by weighing the predicted value against how unsure the model is. This suits the capstone: queries are costly, there are no gradients, and each function has only 15 to 45 points.

Established methods support each part:

- **EI** comes from Jones, Schonlau and Welch (1998). Their EGO (Efficient Global Optimisation) method showed how EI balances explore and exploit.
- **The Matern kernel with ARD (Automatic Relevance Determination)** comes from Rasmussen and Williams (2006). ARD gives each input its own length scale, which shows which inputs matter. In F3 the x1 length scale was long, so I moved x1 alone from 0.615 to 0.85. The output changed by less than the noise, so F3 is in practice a 2D problem.
- **A white noise term**, also from Rasmussen and Williams, lets the GP accept that repeated points differ, as they do in F2 (0.085) and F6 (0.015).

## 2. Academic papers guiding the design

- **Snoek, Larochelle and Adams (2012)** showed that a GP with a Matern 5/2 ARD kernel and EI tunes machine learning hyperparameters well. F7 and F8 are hyperparameter tuning problems, and my F8 model reaches a leave one out Spearman of 0.99.
- **Eriksson et al. (2019)** showed that a small trust region around the best point works better in higher dimensions. This supports my "local EI" box around the best input, which I used for F6 and F8 in Week 6.

These papers give a sound base, but they do not prove my exact mix works, so I keep my own checks.

## 3. Libraries and frameworks

- **scikit-learn** is central: `GaussianProcessRegressor` with Matern and white noise kernels, plus SVM (Support Vector Machine) and small neural networks for my checks
- **SciPy** for the normal distribution in EI and Spearman scores, with **NumPy** and **Matplotlib** for arrays and figures

I chose scikit-learn over BoTorch, a PyTorch based Bayesian optimisation library, because my data is tiny and every step stays easy to read and check. The trade off is that BoTorch has more acquisition functions and built in trust regions, so I wrote my local box search myself.

## 4. Documenting the justifications

In my GitHub repository I will:

- add a "Design decisions" section to `README.md` that links each choice to its paper and to my own evidence
- add `docs/references.md` with each paper and the change it led to
- add a comment in the code where a paper shaped it, such as `# EI as in Jones et al. (1998)`

## 5. Sources to consult next

- **Kernel choice.** My F4 top is very narrow, so I plan to test the rougher Matern 3/2 kernel against Matern 5/2.
- **Noisy functions.** Work on EI for noisy outputs, for F2 and F6.
- **Active learning.** Neil Rubens explained how to choose the most informative test at the lowest cost. My F1 explore query ruled out the middle of the square with one point.
- **Software.** BoTorch, to compare its suggestions with mine on the same data.

## References

- Eriksson, D. et al. (2019) 'Scalable global optimization via local Bayesian optimization', *Advances in Neural Information Processing Systems (NeurIPS)*, 32.
- Jones, D.R., Schonlau, M. and Welch, W.J. (1998) 'Efficient global optimization of expensive black-box functions', *Journal of Global Optimization*, 13(4), pp. 455 to 492.
- Rasmussen, C.E. and Williams, C.K.I. (2006) *Gaussian Processes for Machine Learning*. Cambridge, MA: MIT Press.
- Snoek, J., Larochelle, H. and Adams, R.P. (2012) 'Practical Bayesian optimization of machine learning algorithms', *Advances in Neural Information Processing Systems (NeurIPS)*, 25.
