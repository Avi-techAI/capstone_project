# Required capstone component 14.1: Reflection on my third query

## 1. How my query strategy has changed

In Week 1 I sent the best starting point of each function again, as a baseline. In Week 2 I fitted a GP (Gaussian Process) with a Matern kernel for each function and followed EI (Expected Improvement). For Week 3 the main change was that I stopped taking the model's answer as final. I first tested each model by hiding one point at a time and checking how well it predicted that point. Scores ran from 0.61 on F6 to 0.99 on F4. I then compared three candidates for each function: the best EI point, the highest predicted point and a point close to my current best. I made the final choice myself and took smaller steps where the model was weak.

So I relied on the model where it had earned trust, on F4 and F8, and on simple heuristics elsewhere. On F1 my Week 2 step went the wrong way, so I went the opposite way by the same distance. On F3, F5 and F7 I followed the direction that had worked from Week 1 to Week 2. I did not hand tune the kernel, as the GP fitted its own length scales and noise level.

## 2. How I balance exploration and exploitation

With only 12 points on the 2D (two dimensional) functions and one query a week, every query is costly. In Week 3 I mostly exploited. F4, F5, F6, F7 and F8 used steps near the best known point. F1 was an explore query into an untested area, because my best value was almost zero and a poor result cost me nothing.

The Week 3 outputs gave new bests on five functions: F1, F4 (0.2626 to 0.5540), F5 (3452.92 to 4443.11), F6 (-0.6992 to -0.4242) and F8. F3 and F7 dropped, and F7 fell from 1.5281 to 1.0610. That taught me that repeating a direction without a reason is risky.

## 3. How SVMs would change my approach

I tested a soft margin SVC (Support Vector Classifier) on the data I had before my Week 3 query. I labelled the top 25% of outputs in each function as high and the rest as low, scaled the inputs and used C = 1. I scored each model by leave one out balanced accuracy, where 0.50 means no better than a coin toss.

- **F1, F2 and F3 (12 to 17 points):** linear and RBF (Radial Basis Function) SVMs scored 0.44 to 0.50. Three to five high points are too few to learn a boundary.
- **F4:** linear 0.42, RBF 0.75. The good region is a small pocket in the middle, so only a kernel can wrap around it.
- **F5 and F6:** RBF 0.83 and 0.75, linear 0.77 and 0.66.
- **F7 and F8:** linear 0.77 and 0.72 beat RBF 0.52 and 0.64, so here the extra flexibility overfits.

A kernel SVM helps when the surface is non linear and there is enough data, but not by default. I would use an SVM as a filter that rules out low regions before the GP picks a point, not as a replacement. It throws away how good each point is, and its decision score is not an uncertainty, so it cannot drive EI on its own.

## 4. Limitations of my current model

My leave one out scores flatter the models, because my queries sit close to points I already know. One smoothness setting for the whole space also flattens narrow peaks. F4 later showed this, when a small step dropped the output from 0.5540 to 0.3836.

When I refitted the Week 3 models, some length scales hit the upper limit of 100, which suggests an input barely matters: x8 in F8, x1 in F3, and x1 and x2 in F5. I treat this as something to test, not a fact, because interactions can hide in so little data. F2 shows the opposite problem. Its length scales are very short, 0.03 and 0.01, so the model may chase noise. The same F2 point once gave 0.6112 and 0.6965, so gaps smaller than that tell me little.

## 5. Thinking like a data scientist with incomplete knowledge

This challenge feels like my work in NHS (National Health Service) primary care, where data is limited and each change costs real time. It has taught me to give every query a clear question, to trust a model only as far as its record on unseen data, and to keep measured results apart from predictions. When a result disagrees with the model, I now change the model rather than explain the result away. I also write down my reasoning before I see the output, which keeps me honest about what I really learned.
