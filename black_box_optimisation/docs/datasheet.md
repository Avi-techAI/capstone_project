# Datasheet: Black Box Optimisation Capstone Data

**Student:** Avi Thakur | **Cohort:** IMP-PCMLAI-26-06
**Last updated:** 10 December 2026, after the Week 9 outputs, with the Week 10 inputs waiting for outputs

This datasheet follows the framework from Mini-lesson 21.1. It explains why the data exists, what it holds, how I collected it, how I prepared it, how it can and cannot be used, and how I keep it up to date.

## Motivation

**Why does this data exist?** The capstone gives me eight unknown functions. I cannot see inside them. Each week I can send one input point per function and get back one output value. The goal is to find the input that gives the highest output for each function.

**What task does it support?** It supports two tasks. First, it gives my surrogate models something to learn from when I choose the next query. Second, it lets a reader check every decision I made, because each query sits next to its output and its reason.

**Who created it?** The course supplied the starting data. I chose every weekly query myself and recorded the output that the course portal returned.

## Composition

**What does one record hold?** One input point (a list of numbers between 0 and 0.999999) and one output value. In `data/submissions.json` each weekly record also holds a short reason for the choice.

**Size and format.**

| Function | Inputs | Starting points | Weekly points with an output | What it stands for |
|---|---|---|---|---|
| F1 | 2 | 10 | 9 | Finding a radiation source |
| F2 | 2 | 10 | 9 | A noisy log likelihood |
| F3 | 3 | 15 | 9 | Drug discovery, side effects negated |
| F4 | 4 | 30 | 9 | Warehouse placement |
| F5 | 4 | 20 | 9 | Chemical yield |
| F6 | 5 | 20 | 9 | A cake recipe, negative by design |
| F7 | 6 | 30 | 9 | Tuning six model settings |
| F8 | 8 | 40 | 9 | Tuning eight model settings |

In total there are 175 starting points and 72 weekly points with outputs. The 8 Week 10 points are stored without an output until the portal replies, so `submissions.json` holds 80 weekly records. The starting data is in NumPy (`.npy`) files and the weekly data is one JSON file.

**Gaps and unusual features.**

* **Repeated points.** Every Week 1 input was the best starting point, sent again. F2 has its best point measured three times. I kept repeats as separate records, because the gap between readings shows the noise.
* **Noise.** From those repeats I estimate the noise as about 0.043 on F2, 0.015 on F6, 0.0015 on F3 and F5, and close to zero on F1, F4, F7 and F8. Most of these come from a single pair of readings, so they are rough.
* **Scales.** The outputs differ a lot in size. F1 runs from about 1e-124 to 3e-05 with a few negative values, while F5 runs into the thousands.
* **Clustered sampling.** The weekly points are not a random sample. Most sit close to the best area of each function and extend it by one step each week. On F8, seven of the eight inputs have never moved near the best point. On F7 it is four of six, and on F4 three of four. These are blind spots, not confirmed optima.

**Does it hold personal or sensitive data?** No. The inputs and outputs are numbers produced by the course functions.

## Collection process

* **Starting data.** The course gave one input file and one output file per function.
* **Weekly queries.** Each week I chose eight points, submitted them in the portal, and copied the portal's input and output text into a folder for that week.
* **Strategy.** In Weeks 1 to 7 a Gaussian Process with Expected Improvement guided most choices. From Week 8 I used an honest week by week model test, simple trend curves and one input tests. From Week 10 I run `scripts/weekly_review.py` before choosing. The full method is in `docs/model_card.md`.
* **Time frame.** One round per week from October 2026, 13 rounds in total. Week 10 is the latest round.
* **Order matters.** Each week's point depends on all the earlier results. That is why I test my models week by week and not with leave one out testing.

## Preprocessing and uses

**Transformations.**

* Inputs are kept as given. The portal takes six decimals, so values at the upper edge are written as 0.999999.
* For model fitting, outputs are either standardised (minus the mean, divided by the standard deviation) or turned into ranks mapped to a normal curve. I chose between the two for each function by how well the model ordered held out points.
* The stored raw outputs are never changed. Every transform happens inside the scripts.

**Intended uses.**

* Fitting models of these eight functions and choosing the next query.
* Checking and repeating my weekly decisions.
* Teaching examples of Bayesian optimisation with very little data.

**Inappropriate uses.**

* Judging how a model behaves across the whole input space, because the points cluster near the best areas.
* Treating any single gain as real without comparing it with the noise above.
* Drawing conclusions about real drugs, warehouses, recipes or chemical processes. The functions only stand for those tasks.

## Distribution and maintenance

* **Where it is.** My public GitHub repository, `Avi-techAI/capstone_project`, in the `black_box_optimisation` folder. The starting data is in `data/initial_data/` and every weekly record is in `data/submissions.json`.
* **Terms of use.** It is coursework data shared for learning and review. Peers and facilitators may read, run and reuse it with credit. The function definitions belong to the course.
* **Who maintains it.** I do. I add each week's output when it arrives and check every input and output against the portal text with a script before I upload.
* **Growth.** The record will grow to 13 weekly points per function, 104 in total, when the challenge ends.
