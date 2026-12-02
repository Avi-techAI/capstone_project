# Datasheet: Black Box Optimisation Capstone Data

**Student:** Avi Thakur | **Cohort:** IMP-PCMLAI-26-06
**Last updated:** after the Week 8 outputs, with the Week 9 inputs waiting for outputs

This datasheet describes the data I collected for the capstone. It follows the usual datasheet questions: why the data exists, what it holds, how I collected it, how I prepared it, how it can be used, and how I keep it up to date.

## Motivation

**Why does this data exist?** The capstone gives me eight unknown functions. I cannot see inside them. Each week I can send one input point per function and get back one output value. The goal is to find the input that gives the highest output for each function. The data is my record of every query and every answer, so that I can fit models to it and so that a reader can check each decision I made.

**Who created it?** The course supplied the starting data. I created every weekly query myself and recorded the output that the course portal returned.

## Composition

**What does one record hold?** One input point (a list of numbers between 0 and 1) and one output value. In `submissions.json` each weekly record also holds a short reason for the choice.

**How many records are there?**

| Function | Inputs | Starting points | Weekly points with an output | What it stands for |
|---|---|---|---|---|
| F1 | 2 | 10 | 8 | Finding a radiation source |
| F2 | 2 | 10 | 8 | A noisy log likelihood |
| F3 | 3 | 15 | 8 | Drug discovery, side effects negated |
| F4 | 4 | 30 | 8 | Warehouse placement |
| F5 | 4 | 20 | 8 | Chemical yield |
| F6 | 5 | 20 | 8 | A cake recipe, negative by design |
| F7 | 6 | 30 | 8 | Tuning six model settings |
| F8 | 8 | 40 | 8 | Tuning eight model settings |

In total there are 175 starting points and 64 weekly points with outputs. The Week 9 points are recorded without an output until the portal replies.

**Is anything missing or unusual?**

* Every Week 1 input was the best starting point, sent again. So each function has one point measured twice, and F2 has its best point measured three times. I kept repeats as separate records, because the gap between readings shows the noise.
* Noise sizes from those repeats: F2 about 0.043, F6 about 0.015, F3 and F5 about 0.0014, and close to zero for F1, F4, F7 and F8.
* The output scales are very different. F1 runs from about 1e-124 to 1e-05 with a few negative values, while F5 runs into the thousands.
* The points are not a random sample. Most weekly points sit close to the best area of each function, so the data is dense near the tops and thin elsewhere.

**Does it hold personal or sensitive data?** No. The inputs and outputs are numbers produced by the course functions.

## Collection process

* The starting data came from the course as NumPy files, one input file and one output file per function.
* Each week I chose eight points, submitted them in the portal, and copied the portal's input and output text into a folder for that week.
* The weekly choices were made with the methods described in `docs/model_card.md` and in each week's progress file.
* The order of collection matters. Each week's point depends on all the earlier results, which is why I test my models week by week and not with leave one out testing.

## Preprocessing

* Inputs are kept as given, between 0 and 1. The portal takes six decimals, so values at the upper edge are written as 0.999999.
* For model fitting, outputs are either standardised (minus the mean, divided by the standard deviation) or turned into ranks mapped to a normal curve. I chose between the two for each function by how well the model ordered held out points.
* The raw outputs are never changed in the stored files. Every transform happens inside the scripts.

## Uses

* The data is meant for fitting models of these eight functions and for checking my weekly decisions.
* It is not suited to judging how a model works across the whole input space, because the points cluster near the best areas.
* With 8 to 40 starting points per function and one new point each week, any model fitted to it has very little data, so all scores should be read with care.

## Distribution and maintenance

* The data is in my GitHub repository: the starting data in `data/initial_data/` and every weekly record in `data/submissions.json`.
* I add each week's output to `data/submissions.json` when it arrives. I check every weekly input and output against the portal text with a script before I upload.
* The challenge runs to 13 weekly submissions, so the record will grow to 13 weekly points per function.
