# Required capstone component 15.1: Week 4 reflection

My Week 4 query used a GP (Gaussian Process) per function with Expected Improvement, plus my own judgement. For this reflection I took the exact data behind that choice (13 to 43 points per function) and tested linear regression, an ensemble of 10 small neural networks (one hidden layer of 16 tanh units) and a classifier view. The Week 4 inputs stay as submitted.

## 1. Which inputs acted like support vectors?

The points that matter most sit close together but give very different outputs. In F4, my Week 4 point sat only 0.01 from the Week 3 point, yet the output fell from 0.554 to 0.384, so the top of F4 is a narrow ridge. In F7, Weeks 2 and 3 were 0.11 apart and gave 1.528 and 1.061. In F1, a negative point (-0.0036) lies only 0.07 from my best point, which marks where the signal changes sign. These pairs tell me to take small steps inside the boundary.

## 2. Did I explore how outputs change with the inputs?

Yes. I computed the input gradients of each network at my best point by backpropagation, through the tanh layer back to the inputs. The sign shows which way the prediction rises, and since all eight functions are maximisation, I move with the gradient, not against it. For F6 the gradient agreed with my Week 4 step on four of five inputs (x1 down, x2 up, x3 down, x5 down), and the output improved from -0.424 to -0.414. For F1 the network pointed the wrong way: it said raise both inputs, but my step down raised the output about 15,000 times. With 13 points, a network gradient is a hint, not a rule.

## 3. How could classifiers capture a good versus bad boundary?

I labelled the top 25% of outputs as good and measured leave one out balanced accuracy. Logistic regression scored 0.50 on five of eight functions, because a straight line cannot wrap around an interior peak. The RBF (Radial Basis Function) SVM (Support Vector Machine) scored 0.85 on F4 and 0.92 on F5. The neural network classifier scored 0.71 to 0.92 on all eight. The trade off: a classifier rewards queries deep inside the known good region, while the most useful queries sit near the edge, where a misclassified point costs one week but teaches the most.

## 4. Which model felt most appropriate?

The GP remains my main model. It gives a calibrated uncertainty for Expected Improvement and ARD (Automatic Relevance Determination) length scales that show which inputs matter. Linear regression is the most interpretable, but it only did well on F8 (Spearman 0.92). The network adds flexibility but no reliable uncertainty, so I use it as a second opinion.

## 5. Which inputs showed the steepest gradients?

- F6: x1 (-2.8) by far, then x5 (-1.25).
- F7: x3 (-1.14), and all 10 networks agreed on the sign.
- F8: x1 (-0.64) and x7 (-0.54).
- F5: x4 (+1.73), but x4 already sits at the upper edge, so the only free move is x1 down.

So I can change one or two inputs per week and see which change caused the result.

## 6. How well did the network approximate the boundary?

As a classifier, it matched or beat the SVM on seven of eight functions and reached 0.83 on F1. But F1 has only 3 good points out of 13, so that score rests on very few cases. Backpropagation helped me read it: the gradient near the edge shows which input moves a point across.

## 7. Was the extra flexibility worth it?

Leave one out Spearman (ranking skill):

| Function | Linear | GP | Network |
|---|---|---|---|
| F3 | 0.04 | 0.78 | 0.26 |
| F4 | 0.52 | 0.98 | 0.93 |
| F5 | 0.70 | 0.62 | 0.76 |
| F7 | 0.45 | 0.75 | 0.83 |
| F8 | 0.92 | 0.99 | 0.98 |

The network captured curves that linear regression missed, and it beat the GP on F5 and F7. But it failed on F3, and it needed 10 random seeds to give stable answers. For my plan, I keep the GP to choose points and check each choice against the network gradient. Where the two disagree, as on F7 x6, I take a smaller step.
