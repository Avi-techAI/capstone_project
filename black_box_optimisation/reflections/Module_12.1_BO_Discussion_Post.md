**Bayesian Optimisation for Predicting Patient Cancellations at an NHS Surgery**

In my earlier discussions I looked at predicting which patients are likely to cancel or miss their appointment at the NHS surgery where I work. The model uses past appointment records, such as patient age, how far ahead the appointment was booked, the type of appointment, the day and time, and how many times the patient cancelled before. The output is a simple yes or no: will this patient cancel? Cancellations are much rarer than attended appointments, so the data is imbalanced.

**1. How Bayesian optimisation could help**

My plan is to use a model such as a random forest or gradient boosting for this task. These models work well, but they have several settings that need tuning, for example the number of trees, the maximum depth, the learning rate, the minimum number of samples in a leaf and the class weight. The class weight matters a lot here, because it controls how much attention the model pays to the small group of patients who cancel.

The usual way to tune these settings is grid search, which tries every combination. With five settings and only five values each, that is 3,125 combinations. Each one needs five fold cross validation to give a fair score, so the total becomes more than 15,000 training runs.

Bayesian optimisation reduces this work. It fits a surrogate model, usually a Gaussian Process, that learns the link between the settings and the validation score, for example recall or F1 score. After each run, the surrogate is updated, and an acquisition function such as Expected Improvement chooses the next setting to try. It balances settings that look good already with settings the model is still unsure about. Often 30 to 50 runs are enough, which saves a lot of computer time.

There is also a second use. The surgery could test different reminder plans, such as how many days before the appointment to send a text message. Each test takes weeks of real patient data, so every trial is very expensive. A surrogate model could suggest which reminder plan to try next, instead of testing many options one by one.

**2. Is Bayesian optimisation a good fit?**

Mostly yes, with some limits.

* **Evaluation cost:** For hyperparameter tuning, each run is fairly cheap on surgery sized data, so the saving is useful but not huge. For the reminder plan trials, each test is very expensive, which is where Bayesian optimisation helps the most.
* **Dimensionality:** Around five to eight settings. This is a low number, which suits a Gaussian Process well.
* **Variable types:** Learning rate is continuous, and tree depth and number of trees are whole numbers. The choice of model type is a category. A standard Gaussian Process expects continuous inputs, so whole numbers and categories need extra care, for example rounding or a separate search for each model type.
* **Noise:** The validation score changes with the cross validation split, and this effect is stronger because there are only a few cancellations. A Gaussian Process can include a noise term, but a small gain in score may not be a real improvement.

**3. Questions I still have**

1. **Which score should I optimise?** Missing a patient who will cancel is costly for the surgery, so recall matters. But too many false alarms also waste staff time. I am not sure if I should optimise recall, F1 score, or a custom cost that gives each error a value.
2. **How should I handle the noise?** I am unsure whether to let the Gaussian Process learn the noise level itself, or to measure it first by repeating the same settings with different splits.
3. **Which acquisition function should I choose?** Expected Improvement seems to be the common default, but I do not know when Upper Confidence Bound would be the better choice, or how to set its exploration value.
