# Required capstone component 16.2: Determining a software architecture

**Organising my BBO (Black Box Optimisation) capstone repository**

Repository: https://github.com/Avi-techAI/capstone_project (folder `black_box_optimisation/`)

## 1. Repository structure

**Current state.** After four rounds, everything sits in one flat folder:

- **Front page and data.** `README.md`, `requirements.txt`, `submissions.json` (every weekly input, output and reason) and `initial_data/` (the course starting data).
- **Weekly notes.** `Week_1_Progress.md` to `Week_5_Progress.md`.
- **Code.** Only `visualise_progress.py`, which fits the Gaussian Process models and draws the charts in `figures/`.

**Problems this causes:**

- Data, code and notes are mixed, so a reader cannot see where to start.
- Most importantly, the checks behind my recent reflections are on my Mac but not in the repository. These are the SVM (Support Vector Machine) check from Module 14 (`svm_check.py`) and the neural network and hyperparameter checks from Module 15 (`nn_check.py`, `hp_check.py`). So a reader can see my reasons but cannot rerun them.
- Each script loads the data in its own way, so a change to the data format means editing every script.

**Planned changes:**

```
black_box_optimisation/
  README.md          ← single entry point, with a table of run commands
  requirements.txt   ← package versions
  .gitignore         ← keeps caches out
  data/              ← initial_data/ and submissions.json
  src/               ← common.py: shared data loading and transforms
  scripts/           ← one command per task
  weeks/             ← one progress file per week
  reflections/       ← my module capstone posts
  results/           ← files the scripts save, such as model scores
  figures/           ← charts
  docs/              ← datasheet and model card
```

For reproducibility, I will also:

- set version ranges in `requirements.txt` and write down the exact versions I tested
- make every script read its paths from `src/common.py`, so it runs from any folder
- add `scripts/check_query.py`, which refuses a query with the wrong number of inputs or not written to six decimals
- rerun every script after the move and check that the results do not change

## 2. Libraries and frameworks

My approach relies on four core libraries:

- **scikit-learn**, the centre of the project: Gaussian Process with a Matern kernel, logistic regression, SVM and a small neural network (`MLPRegressor`)
- **NumPy** for array handling
- **SciPy** for the normal distribution in Expected Improvement and for Spearman rank correlation
- **Matplotlib** for the figures

These suit my problem because each function has only 14 to 44 points. A Gaussian Process works well on so little data and gives the uncertainty that Expected Improvement needs. In Module 15 a small scikit-learn network with 16 units already predicted F7 better than my Gaussian Process (Spearman 0.83 against 0.75), so I need no larger framework.

I chose not to use PyTorch or TensorFlow. They are built for large data, GPUs (Graphics Processing Units) and deep networks and need more code even for a small model. BoTorch, built on PyTorch, offers more acquisition functions, but it is a heavy setup for eight small problems. The trade off is that scikit-learn gives fewer options but shorter, clearer code that any reader can run on a laptop.

## 3. Documentation

**What it covers.** `README.md` sets out the challenge, the objective (maximise all eight functions, closer to zero is better for F3 and F6), the input format with an example, my method and the best result per function. Each `Week_N_Progress.md` gives the inputs, the reasons, the explore or exploit choice and what each result taught me.

**Updates needed:**

- add the Week 4 results to the best results table, such as F7 rising to 2.08 and F1 rising about 15,000 times
- add a file table that matches the new folders, and a table that lists every script with the command that runs it
- add a short section on my Module 15 neural network checks
- add `docs/datasheet.md` for the data and its limits, and `docs/model_card.md` for how I choose each input and where that fails

The aim is that anyone who opens the repository can see what I did, why, and how to reproduce it within a few minutes.
