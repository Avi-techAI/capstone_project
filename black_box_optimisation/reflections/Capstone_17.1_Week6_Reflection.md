# Required capstone component 17.1: Week 6 reflection

For Week 6 I kept my Gaussian Process (GP) surrogate with Expected Improvement (EI), refitted on all five weeks. I chose five exploit points (F4 to F8), one explore point (F1) and two tests (F2 and F3).

## 1. Progressive feature extraction

A CNN (Convolutional Neural Network) learns edges first, then textures, then whole objects. Weeks 1 to 3 gave me the "edges": which areas are poor and which inputs matter. Weeks 4 and 5 gave the "textures", such as the F4 line where the outputs rose from 0.384 to 0.554 to 0.647. In Week 6 I began to see "objects". A curve along the F4 line gave a new best of 0.6716, and the F5 x1 trend gave 4678.30.

As in a CNN, each layer works only if the one before is right. For F3 my "edge" was wrong: the model said x3 should go down, but 0.376 gave -0.0313, much worse than the best of -0.0165.

## 2. LeNet and my incremental steps

LeNet read handwritten digits in the 1990s, but the large jump came later, with more data and computing power. My method has not changed since Week 1, but each week adds one point per function. My Week 6 gains were small: F4 up 3.7%, F5 up 4.6% and F7 up 1.1% (2.1092 to 2.1315). As with LeNet, the core idea was right from the start, and progress comes from many small steps.

## 3. Depth, cost and overfitting versus explore and exploit

A deeper CNN can learn more, but on little data it overfits. If I only exploit, I trust a model built on 15 to 45 points too much.

For F1 the best was only 0.0000057 after five weeks, so I spent one query on the point farthest from all F1 data (x1 0.421, x2 0.464). It gave -0.0072, so the middle of the square is a negative area, not a second source. One query ruled out a large area. For F2 I repeated the best point. The three readings (0.611, 0.697 and 0.652) have a mean of 0.653, so any F2 gain smaller than about 0.04 may be noise.

## 4. Building blocks of CNNs

- **Pooling.** Pooling keeps the main signal and ignores small changes, as averaging repeated readings does. For F6 my three best values (-0.424, -0.414 and -0.440) differ by less than twice the noise (0.015), so I treat them as one level, not a ranking. Week 6 (-0.4388) fell inside that band.
- **Convolution.** The GP length scale works like a filter size: it sets how far one point affects its neighbours. For F2 the x2 length scale sits at its upper limit (3.0), so x2 hardly matters. For F3 the x3 length scale is 0.09, so a tiny step changes the output.
- **Loss.** My GP loss treats all points equally, so it smooths the narrow F4 top. Near the top I trust the real results more.

## 5. Deployment and benchmarking

Andrea Dunbar explained that edge AI (Artificial Intelligence) runs next to the sensor, so it must be fast and use very little power. Her always on device first runs a simple yes or no check at a few hundred microwatts, and wakes the CNN only when a person is there. She also said AI is not a cure for everything, and standard methods often work well.

Both ideas shape how I benchmark. One query per function per week is my battery, so I use the simple tool first. In Week 6 a simple curve through three F4 results beat the GP, which predicted only 0.52 at a point that gave 0.672. So I judge each week on more than the best value:

- how many functions improved (three of eight in Week 6)
- whether each change beats the noise
- how close the result was to the prediction (F8: 9.945 predicted, 9.9445 received)
- whether each explore query ruled out an area, as the F1 query did
