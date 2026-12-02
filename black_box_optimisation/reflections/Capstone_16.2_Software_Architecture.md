# Required capstone component 16.2: Determining a software architecture

Repository: https://github.com/Avi-techAI/capstone_project (folder `black_box_optimisation`)

## 1. Repository structure

**How it was organised.** Until this week the repository was flat. One folder held the README, `submissions.json` (every weekly input, output and reason), the nine weekly progress files, `initial_data/`, `visualise_progress.py`, `figures/`, `docs/` (a datasheet and a model card) and `requirements.txt`. A small script on my Mac copies these files into the repository and asks me to confirm before each push.

**What was missing.** The scripts I use to choose each week's inputs (`honest_test.py`, `committee_bo.py` and `model_benchmark.py`) and my model checks (`nn_check.py` and `hp_check.py`) were on my Mac but not in the repository. So a reader could not rerun them to check my choices.

**Changes I made this week:**

| Folder | What it holds |
|---|---|
| `data/` | `initial_data/` and `submissions.json` |
| `src/` | `common.py`, the shared code for loading data and transforms |
| `scripts/` | the weekly scripts, each run with one command, such as `python scripts/honest_test.py 9` |
| `weeks/` | the weekly progress files |
| `reflections/` | my module discussion posts |
| `results/` | files the scripts save, such as model scores |
| `figures/` and `docs/` | as before |

I also set version ranges in `requirements.txt` and wrote down the exact versions I tested. I added a `.gitignore` for cache files and `check_query.py`, which refuses any query with the wrong number of inputs or not written to six decimals. I reran the scripts in the new layout and got the same results. My push script now sends every folder.

## 2. Coding libraries and packages

My work rests on four libraries:

- **scikit-learn** for all the models: Gaussian Process, Random Forest, SVR (Support Vector Regression) and a small neural network
- **NumPy** for the data
- **SciPy** for statistics such as Spearman rank correlation
- **Matplotlib** for the charts

These suit my problem because each function has only 18 to 48 points. A Gaussian Process works well on so little data and gives the uncertainty that Expected Improvement needs. In Module 15 a small scikit-learn network with 16 units already predicted F7 better than my GP, so I do not need a larger framework.

I did consider PyTorch and TensorFlow. They are built for large data, GPUs (Graphics Processing Units) and deep networks, and need more code even for a small model. A library such as BoTorch, built on PyTorch, offers more acquisition functions, but it is a heavy setup for eight small problems. The trade off is that scikit-learn gives fewer options but shorter, clearer code that any reader can run on a laptop.

## 3. Documentation

**What it covers.** The README sets out the challenge, the objective (maximise all eight functions, where closer to zero is better for F3 and F6), the input format with an example, my method and the best result for each function. A "Strategy by week" table gives the method, the explore or exploit choice and the main lesson for each week. The datasheet describes the data and its limits, and the model card describes how I choose each input and where that fails.

**Updates I made:**

1. A new file table that matches the folders, and a table that lists every script with the command that runs it.
2. A short section on the neural network checks from Module 15, since they now inform my choices.
3. A clear note that I used leave one out testing until Week 7 and the honest week by week test from Week 8, so readers can compare scores fairly.

**Still to do:** add Week 9 to the best results table once the outputs arrive.
