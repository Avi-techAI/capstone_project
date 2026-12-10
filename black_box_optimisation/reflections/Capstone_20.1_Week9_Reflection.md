# Required capstone component 20.1: Week 9 reflection

**Week 9: smaller gains, sudden jumps and four rounds left**

My ninth queries draw on 18 points for F1 and F2 and up to 48 for F8. I describe them in words here instead of giving exact values. For F1, I took a short step along my fitted curve and stopped before its predicted top. For F2, I explored an untried gap on the good ridge. The other six are one input tests, where I start from my best point and change only one input. I lowered x2 a little on F3, and further on F4, where that change gave my Week 8 gain. I moved x3 just below the upper edge on F5 and lowered x1 on F6, as two models suggest. I lowered x5 a little on F7 and raised x2 a little on F8.

## 1. Scaling laws and diminishing returns

In LLMs (Large Language Models), loss falls as a power law of data and compute, so each extra unit buys a little less.

- **Fewer new bests each week.** Counting even tiny gains, my new bests per week ran 5, 5, 5, 4, 4, 3, 3 and 3.
- **F8 is the clearest case.** Its gains were 0.327, 0.018, 0.0017 and 0.0008, each much smaller than the one before. So for Week 9 I use a small one input step on x2, not a wide search.
- **F5 is the exception.** Since Week 5 its gains grew each week: 31, 205, 974 and 3010. Steady gains last only while a clear trend exists.
- **Model size against data.** The Chinchilla result showed that a smaller model with enough data can beat a larger one. With 18 to 48 points, simple tools such as Random Forest and one input tests suit the data better than large flexible models.

## 2. Where emergent behaviours change my expectations

Emergent abilities appear suddenly once a model passes a threshold, and some of my functions behave the same way.

- **F1** stayed near zero for three weeks, then jumped about 15,000 times in Week 4 once a query reached the narrow area near the source.
- **F5** rose 53% in one step when all four inputs reached the upper edge.
- **Sudden drops** happen too. On F7, one larger step in x5 alone cost 0.81.

To prepare for them:

- I use one input tests, so any jump or drop has one clear cause
- I write each prediction down before I submit, then compare it with the real result
- my F1 curve can change sign, and I stop short of its predicted top

## 3. Trade offs between cost, robustness and performance

- **Cost.** I get one query per function per week, and four rounds remain after this one. Computing is cheap, so I run every check before I spend a query.
- **Robustness.** In Week 8 I learned that leave one out scores can look too good. I now use an honest test that trains only on earlier weeks, and I check every point under two Matern kernels. For F4 I dropped the Random Forest top point, because a different random seed moved its x2 over a wide range. I made a one input step on x2 instead.
- **Performance.** I am scored on my best value, so a failed test does not lower it. This makes the F5 test cheap: it will probably give less, but it tells me whether the corner is the top.

## 4. Balancing predictable optimisation with sudden change

I treat the eight functions as a portfolio:

- **Small steps where the trend is clear:** F1, F3, F4, F7 and F8.
- **One clear question:** F5.
- **Exploration where a sudden gain is possible:** F2 and F6.

Module 20 did not change these points, because my plan already spends most queries on steady gains and keeps a few for surprises. After Week 9 I will move to exploiting the best point I know for each function.

Scaling gives me steady gains where a trend is clear, but a sudden jump or drop can still appear anywhere. I let the real results decide where my last few queries go.
