**Capstone Week 1: Reflection on My First Submission**

**1. The main principle I used**

For this first round, I used only the data the course gave us. For each function, I found the input with the highest output in the starting data and sent that same input to the portal. So my Week 1 choice was pure exploitation of what I already knew.

I did not build a model this week because the starting data is small. F1 and F2 have only 10 points each, and F8 has 40 points spread across eight dimensions. A Gaussian Process trained on so few points can give answers that look precise but are not reliable.

Sending the best known point also helps in two ways. It gives me a portal result to compare every later week against. It also shows whether the portal returns the same value for the same input. This matters because the course says F2 is noisy, so I want to see how large that noise is.

This is how I thought about each function:

* **F1 (2D, radiation detection):** A reading is only non-zero close to a source, so almost every output is near zero. I sent the point with the highest small positive value.
* **F2 (2D, noisy log-likelihood):** The higher outputs are found when x1 is near 0.70, so I chose the best point in that area.
* **F3 (3D, drug discovery), F4 (4D, warehouse model) and F6 (5D, cake recipe):** All the outputs are negative. Here the goal is to get as close to zero as possible, so I sent the least negative point.
* **F5 (4D, chemical yield):** One point gave about 1089, far higher than the others. The course describes F5 as usually having a single peak, so starting there makes sense.
* **F7 (6D) and F8 (8D), model tuning:** With so many inputs, the best known point is the only strong lead I have, so I started there.

**2. The functions I found most difficult**

F1 was the most difficult. Because only points close to a source give a signal, nearly all outputs are tiny numbers close to zero, and the only clear value is negative. The course also says there can be strong and weak sources, so there may be more than one peak. I cannot tell if the high values are in one very small area or in a larger area that the starting points have missed. Knowing roughly how far a source's signal reaches would have helped.

F8 was difficult for a different reason. With eight inputs and only 40 points, most of the input space has no data at all, so any model will be uncertain almost everywhere. It would have helped to know which of the eight inputs have the biggest effect on the output.

**3. How I plan to change my approach**

From Week 2, I will move to Bayesian Optimisation. Each week I will:

1. **Fit a Gaussian Process for each function** on all data so far, with a separate length scale for each input, so the model can learn which inputs matter more. For F2 I will include a noise term.
2. **Test the model before I use it.** I will use leave one out validation and check the Spearman correlation, which tells me if the model puts the known points in the right order. If the score is poor, I will stay closer to the best point I already have.
3. **Rescale the outputs where needed.** F5 goes from about 0.1 to 1089, and F1 is almost all zeros. Ranking the outputs can help.
4. **Compare three options for each function:** the Expected Improvement point, the point with the highest predicted value, and a small step near the current best. I will then choose one based on how much I trust that function's model.
5. **Match the balance to each function.** F5 has one peak, so I will mostly exploit. F4 has many local optima and F1 may have more than one source, so I will explore more there. For F8, finding a strong local peak is a sensible goal.

For F2, I will not treat one high result as a real improvement unless it is clearly higher than the noise.
