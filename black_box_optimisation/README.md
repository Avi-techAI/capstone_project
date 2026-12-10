# Black Box Optimisation Capstone

**Student:** Avi Thakur | **Cohort:** IMP-PCMLAI-26-06
**Course:** Imperial College London Professional Certificate in Machine Learning and Artificial Intelligence

## The challenge

There are eight unknown functions, from 2 to 8 inputs each. Every input is a number between 0 and 1. I cannot see inside the functions. Each week I may send one input point per function and get back one output value. The goal is to find the input that gives the highest output for each function, with as few queries as possible.

| Function | Inputs | What it stands for |
|---|---|---|
| F1 | 2 | Finding a radiation source. The output is close to zero except near a source. |
| F2 | 2 | A noisy log likelihood with local optima. |
| F3 | 3 | Drug discovery. Side effects are negated, so closer to zero is better. |
| F4 | 4 | Warehouse placement with many local optima. |
| F5 | 4 | Chemical yield, usually with a single peak. |
| F6 | 5 | A cake recipe. The score is negative by design, so closer to zero is better. |
| F7 | 6 | Tuning six settings of a machine learning model. |
| F8 | 8 | Tuning eight settings of a machine learning model. |

## Objective

My objective is to find the input that gives the highest output for each of the eight functions within the weekly query budget. All eight are maximisation problems. The course marks my reasoning each week, not only the best value, so for every query I record the method, whether it explores or exploits, what the result taught me and my plan for the next round.

## Inputs and outputs

* **Starting data.** The course gave me a small set of known points for each function: 10 for F1 and F2, 15 for F3, 20 for F5 and F6, 30 for F4 and F7, and 40 for F8. These sit in `data/initial_data/`.
* **Input I send.** One point per function each week. Each value is between 0 and 1 and is written to six decimal places, joined by hyphens. For example, a 2 input point looks like `0.689353-0.670647`.
* **Output I receive.** One number per function, the value of the unknown function at that point. Higher is better for all eight.
* **Record.** Every input, output and the reason for each choice is stored in `data/submissions.json`, and each week has its own progress file in `weeks/`.

## My method

For Weeks 1 to 7 I used one method for all eight functions: a Gaussian Process with a Matern kernel and Expected Improvement, checked by leave one out testing. From Week 8 I use a different method for each function, chosen by how well that method is shown to work on that function.

1. For each function I fit models on the starting data plus every weekly result so far.
2. I test ten kinds of model, not one: three Gaussian Process kernels (Matern, RBF and Rational Quadratic), Random Forest, Extra Trees, Gradient Boosting, Support Vector Regression, nearest neighbours, a neural network and polynomial regression with ridge regularisation.
3. I score each model the way the real task works. For each week I train only on the starting data and the earlier weeks, then predict that week's point. Leave one out testing is not safe here, because it lets a model see later weeks when it predicts an earlier one, and that makes every score look far better than it is.
4. For each function I then choose how to decide. Where a model passes that honest test, I use it. Where no model passes, I use a designed experiment that changes one input at a time, or space filling if there is nothing left to refine. Where the raw results show a clear trend, I follow the trend and ignore the models.
5. I check every candidate against the results I already have, and I reject any point that contradicts something I have measured directly.
6. From Week 10 these checks run BEFORE I choose anything, through `scripts/weekly_review.py`. For each function it lists every pair of runs that differ in one input, tests whether each gain is bigger than the noise, flags trends that are running out, and names the inputs never moved near the best point. I had been choosing first and finding the gaps afterwards, which is the wrong order.

The weekly notes record which method was used for each function and why. Leave one out scores in the Week 1 to 7 files are higher than the honest test scores from Week 8, so the two should not be compared directly.

### Neural network checks (Module 15)

I also tested a small neural network surrogate (one hidden layer of 16 units) on the data behind my Week 4 query. It ranked unseen points better than my Gaussian Process on F5 and F7, but worse on F3, and it needed an ensemble of networks with different random seeds to give stable answers. I use it as a second opinion: where its gradient and my main model disagree, I take a smaller step. The scripts are `scripts/nn_check.py` and `scripts/hp_check.py`.

## Best result so far (after Week 9)

| Function | Best output | Week found | From starting data |
|---|---|---|---|
| F1 | 2.71e-05 | 9 | 7.71e-16 |
| F2 | 0.6965 | 1 | 0.6112 |
| F3 | -0.013712 | 9 | -0.0348 |
| F4 | 0.7055 | 8 | -4.0255 |
| F5 | 8662.41 | 8 | 1088.86 |
| F6 | -0.3409 | 9 | -0.7143 |
| F7 | 2.1737 | 9 | 1.3650 |
| F8 | 9.95000 | 9 | 9.5985 |

F5 is now 8.0 times its starting value and F1 has risen by eleven orders of magnitude. F6 broke a five week plateau in Week 9 by changing one input, and F7 is still moving. F2 has not improved since Week 1 and its noise of 0.043 is as large as the gains left in it. F4 and F8 are close to settled, with F8 now gaining in the third decimal.

![Best output so far for each function](figures/01_convergence.png)

## Strategy by week

| Week | Module | Method | Explore or exploit | Main lesson |
|---|---|---|---|---|
| 1 | 12 | Sent the best starting point of each function again | Baseline | F2 gave 0.6965 against 0.6112 for the same point, so F2 is noisy |
| 2 | 13 | Gaussian Process (Matern 2.5) with Expected Improvement | Mostly exploit, probes on F1 and F2 | F4 rose from -4.03 to 0.26 and F8 to 9.93; the F1 step went the wrong way |
| 3 | 14 | Same model, checked by leave one out testing | Exploit, with a new area tested on F1 | F6 rose from -0.70 to -0.42 and F4 to 0.55 |
| 4 | 15 | Same model plus a log curve for F1; final points by judgement | Mostly exploit | F7 jumped to 2.08; a small F4 step dropped 0.55 to 0.38, so the F4 top is narrow |
| 5 | 16 | Same model; asked if one more point near the best was still useful | 4 exploit, 4 explore | New bests on F3, F4, F5 and F7; F1 came back negative |
| 6 | 17 | Same model plus a noise check from repeated points | 5 exploit, F1 explore, F2 repeat, F3 one input test | Noise is only large on F2, F6 and F3; the middle of F1 is negative |
| 7 | 18 | Matern 1.5 against Matern 2.5, kernel chosen per function | 5 exploit, F2 explore, F3 and F4 tests | F1, F5 and F8 new bests; changing two F3 inputs at once taught me nothing |
| 8 | 19 | Ten model types and an honest week by week test; model, test or trend per function | Mixed: models, trends, one input tests and a far point on F6 | Leave one out scores were too high; Random Forest found the F4 best; F5 reached 8662 at the corner |
| 9 | 20 | Honest test with seven weeks; both Matern kernels checked on every point | 6 one input tests, F2 explore in a gap on the good ridge, F1 curve | Five new bests: F1, F3, F6, F7, F8. F6 broke a five week plateau on x1 alone. F4 fell 0.31 on a small x2 drop and F5 lost 876 when x3 left the boundary |
| 10 | 21 | Wrote the checks into `scripts/weekly_review.py` and ran them BEFORE choosing, not after | 6 one input tests, F2 reread, F5 blind spot | Three of my first picks were wrong and the briefing caught all three: an F3 gain that was really noise, an F4 pick moving four inputs at once, and an F5 claim resting on half its inputs |

More detail is in each week's file below, in [`docs/datasheet.md`](docs/datasheet.md) for the data and in [`docs/model_card.md`](docs/model_card.md) for the method.

## Weekly notes

Each week has its own file with the inputs, the outputs, what I learned and the plan for the next round. Capstone Week 1 runs with Module 12, so the module number is always the week number plus 11.

* [Week 1](weeks/Week_1_Progress.md)  (Module 12)
* [Week 2](weeks/Week_2_Progress.md)  (Module 13)
* [Week 3](weeks/Week_3_Progress.md)  (Module 14)
* [Week 4](weeks/Week_4_Progress.md)  (Module 15)
* [Week 5](weeks/Week_5_Progress.md)  (Module 16)
* [Week 6](weeks/Week_6_Progress.md)  (Module 17)
* [Week 7](weeks/Week_7_Progress.md)  (Module 18)
* [Week 8](weeks/Week_8_Progress.md)  (Module 19)
* [Week 9](weeks/Week_9_Progress.md)  (Module 20)
* [Week 10](weeks/Week_10_Progress.md)  (Module 21)

## Files in this repository

| Folder or file | What it holds |
|---|---|
| `data/initial_data/` | The starting data given by the course |
| `data/submissions.json` | Every weekly input and output, and the reason for each choice |
| `src/common.py` | Shared code: folder paths, data loading and output transforms |
| `scripts/` | The scripts I run each week (see the table below) |
| `weeks/` | One progress file per week |
| `reflections/` | My capstone discussion posts for each module |
| `results/` | Files the scripts save, such as model scores |
| `figures/` | Progress charts, model quality and input sensitivity |
| `docs/datasheet.md` | What the data holds, how it was collected and its limits |
| `docs/model_card.md` | How I choose each week's inputs, how well it works and its limits |
| `requirements.txt` | The Python packages and the versions I tested with |

## How to run the scripts

Install the packages once, then run each script from this folder:

```
pip install -r requirements.txt
```

| Script | What it does | Command |
|---|---|---|
| `weekly_review.py` | Weekly briefing, run BEFORE choosing inputs. Tests every gain against the noise, flags trends that are running out, and lists inputs never moved near the best point | `python scripts/weekly_review.py` |
| `visualise_progress.py` | Draws every chart in `figures/` | `python scripts/visualise_progress.py` |
| `honest_test.py` | Tests ten model types week by week, each trained only on earlier weeks | `python scripts/honest_test.py 8` |
| `model_benchmark.py` | Ranks the ten model types by leave one out testing and saves the top three per function | `python scripts/model_benchmark.py` |
| `committee_bo.py` | Combines the top three models and four acquisition functions into one suggested point per function (run `model_benchmark.py` first) | `python scripts/committee_bo.py` |
| `nn_check.py` | Neural network surrogate, its input gradients and a good versus bad classifier view (Module 15) | `python scripts/nn_check.py` |
| `hp_check.py` | Changes one neural network hyperparameter at a time (Module 15) | `python scripts/hp_check.py 4 7 8` |
| `check_query.py` | Checks that each query has the right number of inputs, each written as 0.xxxxxx | `python scripts/check_query.py 9` |

The number after `honest_test.py` is the last week with an output. The number after `check_query.py` is the week to check.
