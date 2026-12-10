# Required capstone component 19.1: Week 8 reflection

**Week 8: the week I found my model scores were too good to be true**

My queries come from Python code, not from an LLM (Large Language Model). An AI (Artificial Intelligence) assistant helped me write code and organise my notes, so I answer for that role, and I use the LLM ideas as analogies for my own method.

## 1. Prompt patterns

- **Few shot.** My starting data and weekly results act like the examples in a few shot prompt. The model learns only from them.
- **Simple versus structured.** Until Week 7 I used one simple rule for all eight functions. In Week 8 I moved to a structured set of rules: use a model only if it passes an honest test, run a one input test where none passes, follow a clear trend in the raw results, and pick a far point when nothing is left to refine.
- **With the assistant,** short prompts worked for quick ideas, but structured prompts with the full data and the six decimal rule gave far more reliable answers.

## 2. Decoding settings as analogies

- **Temperature** is like my exploration weight. For F5 I used "low temperature" and followed the trend to the corner. For F6 I used "high temperature" and picked the point farthest from all my data (0.919 away).
- **Top k** is like keeping only trusted models. In Week 8 I kept only models that passed the honest test.
- **Max tokens** is like my budget: one query per function per week.

## 3. Token boundaries and odd inputs

A query such as `0.123456-0.654321` can be split into odd tokens or read as a subtraction. So I always format queries in code, never by hand, and check the number of inputs and the six decimals before I submit. F1 outputs can be as small as 1e-16, so I use a rank transform to stop the tiny scale from confusing the model. I also checked that none of my eight points repeated a point already sent.

## 4. Limitations at 17 points

- **Overfitting the test.** My leave one out test let each model see later weeks when it predicted earlier ones. When I trained only on earlier weeks, the GP (Gaussian Process) with a Matern kernel fell from 0.82 to -0.16.
- **Attention to the wrong context.** When several models headed for the same empty area, my agreement score read 1.000. For F7 that meant x3 at 0.729, which I had already measured as worse.
- **Diminishing returns.** F8 now gains about 0.001 per week, and my five best F6 values lie within 0.025.

## 5. Reducing "hallucinations"

- **Ground every point in real results.** I rejected any suggestion that went against a point I had already measured.
- **Drop models that only look good.** Polynomial with ridge scored 1.00 on F8 in leave one out testing, but came bottom in the honest test.
- **Know each model's blind spot.** Tree models cannot predict above their highest training value, so I did not use them to push F5 further.
- **With the assistant,** I asked it to check every number against the raw data with a script.

## 6. Scaling up

With more data, I would pass only the relevant history, such as the points near the best, rather than every result. I would keep all numbers in code and let the honest test grow by one week each round.

## 7. Thinking like a practitioner

The Week 8 results backed the new rules. All three new bests came from them: F5 rose 53% to 8662.41 by following the trend, F4 reached 0.7055 with the Random Forest that passed the honest test, and F3 improved to -0.0140 with a one input test. The F6 far point gave -2.15, which was a poor value, as I expected, but it ruled out a whole corner. The lesson is simple: a score that looks too good may be wrong, and the real results are the final test.
