# Required capstone component 16.1: Week 5 reflection

For Week 5 I kept my Gaussian Process (GP) surrogate with Expected Improvement (EI), but I asked whether a fifth point near the best was still the most useful thing to learn. I split the round into four exploit points (F1, F4, F6, F7) and four explore points (F2, F3, F5, F8).

## 1. Hierarchical feature learning

A deep network learns simple features first, such as edges, and builds more complex ones on top. I used the same idea in order: first learn which inputs matter, then the direction, then fine steps. The GP said x1 hardly matters in F3 and F5, so I tested only x1. In F3, moving x1 from 0.615 to 0.85 gave -0.0165, the same as the best. So F3 is really a 2D problem in x2 and x3. In F5, raising x1 to 0.30 gave a new best of 4473.75, so x1 is flat over a wide range.

## 2. AlexNet and my incremental steps

AlexNet made a large jump because several pieces came together: more data, GPUs (Graphics Processing Units), ReLU (Rectified Linear Unit) and dropout. Most of my progress is small, such as F7 moving from 2.08 to 2.11. My one large jump came from a better representation. In F1 the outputs were tiny and spread over many powers of ten, so I fitted a curve to the log of the output, and F1 rose about 15,000 times in Week 4. But in Week 5 the same curve led me past the top, and F1 turned negative (-0.00155). A good representation can still mislead outside its data.

## 3. Depth and complexity versus explore and exploit

A deeper network learns more but costs more. Week 5 showed the same trade off. The exploit points gave a 17% gain on F4 (0.554 to 0.647) and new bests on F7. The explore points on F2 (-0.003) and F8 (9.855) were below the best, but they taught me that the F2 corner and the F8 EI area are poor.

## 4. Building blocks of neural networks

- **Inputs.** A network trains better on well scaled data. I choose raw or rank outputs for each function by leave one out Spearman for the same reason. For F5 the raw model fit far better (R2 0.95 against 0.43).
- **Loss.** The GP fits all points as a whole, so it smoothed over the narrow top of F4 and predicted 0.47 at a point that really gave 0.554. Near the top, I trusted the real results more than the model.

## 5. Framework: prototype or production?

In Week 5 my approach was closer to rapid prototyping, like PyTorch. I changed my checks each week and blended candidates by judgement. Next I want a more structured design, closer to production: one data file (submissions.json), a fixed test that scores each model the same way every week, and scripts in my GitHub repository that others can rerun.

## 6. Benchmarks from real use cases

Giovanni Liotta's startup first used networks trained on professional football, but they did not fit phone videos of youth games, so the team trained its own. He also quoted Johan Cruyff: a player touches the ball for about three minutes, and you judge him by the other 87. Both ideas shape my benchmark. I judge each function on its own terms, not by one score, and I value queries that do not set a new best. In Week 5, the F2 and F8 points ruled out two poor areas.
