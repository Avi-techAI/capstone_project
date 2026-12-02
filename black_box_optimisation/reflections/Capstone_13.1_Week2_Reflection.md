# Required capstone component 13.1: Week 2 strategy reflection

## 1. Main change in strategy and what prompted it

Week 1 was a baseline, where I submitted the best point already in the starting data. Week 2 was my first model based week. I fitted a separate Gaussian Process per function with an ARD Matern 2.5 kernel and a white noise term, picked raw or rank outputs by leave one out Spearman, then chose each query with Expected Improvement and checked it against the highest predicted mean.

The push came from model behaviour, not from the outputs. My first attempt failed and I threw it away. Three functions returned 0.374540-0.950714, which is what numpy gives with seed 42, so the optimiser had found a flat surface and handed back its own start. The length scales had collapsed to the lower bound of 1e-05. I had also used one exploration value of 0.01 across functions whose ranges differ hugely, and F1 spans only 0.004, so Expected Improvement sat at zero there. I bounded the length scales to 0.05 and 3.0, scaled exploration per function, and tested both transforms, which split four and four.

## 2. Exploration against exploitation

I let each model's skill decide rather than pick one stance for all eight. Where leave one out Spearman was high and the two methods agreed, I exploited. F4, F5, F6 and F8 all had their Expected Improvement point within 0.04 of the exploit point, so I took a short step near the best region. Where skill was low I probed, so F1 and F2 were information buys, not score attempts.

The trade off is the single query per function each week. Exploiting a weak model repeats ground I cannot trust, and exploring a function I already understand wastes the only shot. The outputs supported the split. F3, F4, F5, F7 and F8 improved, with F5 up from 1088.86 to 3452.92, while both probes gave nothing.

## 3. Influence of peers and recent outputs

I was away, so I read the board after I submitted. Peers reported length scale convergence warnings on the higher dimensional functions, which is the same collapse I hit and supports ARD over one shared length scale. They also used agreement between two methods as a confidence check, as my gap column does.

## 4. Assumptions a linear or logistic model would break

Take F1. It sits near zero almost everywhere and only lifts near a source, so a constant gradient is wrong by design. My one large value there is negative, so the sign flips, and a straight line cannot hold a peak and a dip. F2 breaks constant variance, since the same point returned 0.6112 once and 0.6965 another time. Size is the wider problem. F8 has eight inputs and eleven points, so a linear fit leaves no room for interaction terms.

## 5. Local linearity and decision boundaries

F5 is smooth with a single peak, so near x1 = 0.20 a small local linear fit would serve for one short step. A threshold classifier, say output above my current best, would work on F4 and F8, where the strong region is one blob. It would fail on F1, where the positive region is a thin shell around a source and a single straight boundary would label most of it negative.

## 6. Did feature effects help

Yes. The ARD length scales act as feature importance. On F2 the length scale for x2 ran to the bound, which said x2 barely matters, so I held x1 near 0.72 and tested the low end of x2. On F4 all four inputs peaked near 0.43, which is why I exploited that point.
