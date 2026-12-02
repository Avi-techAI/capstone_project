# Black Box Optimisation Capstone: README draft

Repository: https://github.com/Avi-techAI/capstone_project (folder `black_box_optimisation`)

## 1. Project overview

This project asks me to maximise eight unknown functions. I can send an input and read the output, but I cannot see inside the functions. Each function stands for a real problem where every test is costly, such as finding a radiation source, reducing a drug's side effects or tuning the settings of a machine learning model.

This mirrors real ML (Machine Learning) work, where each experiment costs time or money and a full grid search is not possible. The skill is to learn a lot from a few well chosen tests.

I work in NHS (National Health Service) primary care, where data is limited and every change to a service has a real cost. This project gives me practice in planning small experiments, checking models honestly and explaining each decision.

## 2. Inputs and outputs

- **Starting data:** 10 points for F1 and F2, 15 for F3, 20 for F5 and F6, 30 for F4 and F7, and 40 for F8.
- **Input:** one point per function each week, with 2 to 8 values between 0 and 1, written to six decimals and joined by hyphens. Example for F1: `0.689353-0.670647`.
- **Output:** one number per function, the value of the unknown function at that point.
- **Record:** every input, output and reason is stored in `submissions.json`, with one progress file per week.

## 3. Challenge objectives

All eight functions are maximisation problems. For F3 and F6 every output is negative, so closer to zero is better. The limits are one query per function per week, results that arrive days later, no knowledge of each function's shape, and noise on some functions. Repeating a point showed me that F2 is noisy: the same input gave 0.6112 and 0.6965. I aim to justify every query, not only to chase the highest value.

## 4. Technical approach

**Weeks 1 to 3.** In Week 1 I sent the best starting point of each function again, as a baseline. In Week 2 I fitted a GP (Gaussian Process) with a Matern kernel for each function and followed EI (Expected Improvement). In Week 3 I first tested each model by hiding one point at a time, then compared the EI point, the highest predicted point and a point near my best, and chose the final input myself.

**How it changed later.** In Week 6 I used repeated points to measure noise. In Week 7 I found that a rougher Matern kernel predicted as well or better on all eight functions, so I now choose the kernel per function. In Week 8 I replaced leave one out testing with an honest week by week test, where each model only sees earlier weeks. I now compare ten model types, including SVR (Support Vector Regression), Random Forest and polynomial ridge regression. Random Forest found my best F4 point, 0.7055.

**SVMs and regression.** I tested soft margin SVMs (Support Vector Machines) that label the top 25% of points as high. They did no better than chance on F1 to F3, while an RBF (Radial Basis Function) kernel clearly helped on F4. I use them only to rule out poor regions, because they give no uncertainty to guide the next query.

**Exploration and exploitation.** I decide per function. Where a model passes the honest test, I follow it. Where none passes, I change one input at a time. Where the raw results show a clear trend, I follow the trend. I explore when a function has stalled, as on F1 and F6. I check each candidate against results I have already measured, and I keep a "Strategy by week" table, a datasheet and a model card so anyone can follow each decision.

**Results so far (after Week 8):** F5 rose from 1088.86 to 8662.41, F4 from -4.0255 to 0.7055, and F1 by eleven orders of magnitude.
