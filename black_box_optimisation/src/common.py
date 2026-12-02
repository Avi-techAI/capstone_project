"""Shared code for my black box capstone scripts.

Every script in scripts/ imports from here, so the folder paths, the data
loading and the output transforms are written once. The paths are set from
the location of this file, so a script works from any folder.
"""
import json
import os

import numpy as np
from scipy.stats import norm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
INITIAL = os.path.join(DATA, "initial_data")
SUBMISSIONS = os.path.join(DATA, "submissions.json")
RESULTS = os.path.join(ROOT, "results")
FIGS = os.path.join(ROOT, "figures")

FUNCTIONS = [f"F{i}" for i in range(1, 9)]
DIMS = {"F1": 2, "F2": 2, "F3": 3, "F4": 4, "F5": 4, "F6": 5, "F7": 6, "F8": 8}

# Noise size per function, measured from repeated points (Week 6).
NOISE = {"F1": 1e-8, "F2": 0.043, "F3": 0.0015, "F4": 1e-5,
         "F5": 0.0015, "F6": 0.0151, "F7": 1e-6, "F8": 1e-8}

# Output transform per function, chosen by leave one out Spearman.
# Rank suits outputs with a very skewed scale (F1). Raw keeps size
# information where it matters (F5). See visualise_progress.py for the scores.
TRANSFORM = {"F1": "rank", "F2": "raw", "F3": "rank", "F4": "raw",
             "F5": "raw", "F6": "rank", "F7": "rank", "F8": "raw"}


def load_submissions():
    """Read every weekly input, output and reason."""
    with open(SUBMISSIONS) as fh:
        return json.load(fh)


def load_initial(key):
    """Starting data given by the course for one function, such as 'F4'."""
    i = key[1]
    X = np.load(os.path.join(INITIAL, f"function_{i}", "initial_inputs.npy"))
    Y = np.load(os.path.join(INITIAL, f"function_{i}", "initial_outputs.npy"))
    return X, Y


def load_function(key, upto=99, sub=None):
    """Starting data plus every weekly result up to week `upto`.

    Returns X, Y, the number of starting points and the list of weeks added.
    Weeks still waiting for an output are skipped.
    """
    sub = sub or load_submissions()
    X, Y = load_initial(key)
    n0, weeks = len(X), []
    wk = sub["functions"][key]["weeks"]
    for w in sorted(wk, key=int):
        d = wk[w]
        if d["output"] is not None and int(w) <= upto:
            X = np.vstack([X, np.array(d["input"]).reshape(1, -1)])
            Y = np.append(Y, d["output"])
            weeks.append(int(w))
    return X, Y, n0, weeks


def rank_gauss(y):
    """Rank of each output turned into a normal score. Keeps the order, removes the scale."""
    n = len(y)
    r = np.argsort(np.argsort(y))
    return norm.ppf((r + 0.5) / n)


def standardise(y):
    """Plain z score. Keeps the size information that rank_gauss removes."""
    return (y - y.mean()) / y.std()


def transform(key, y):
    """Apply the chosen transform for this function."""
    return rank_gauss(y) if TRANSFORM.get(key, "rank") == "rank" else standardise(y)


def results_path(name):
    """Path for a script output file inside results/."""
    os.makedirs(RESULTS, exist_ok=True)
    return os.path.join(RESULTS, name)


def format_query(x):
    """Portal format: six decimals joined by hyphens, such as 0.123456-0.654321."""
    return "-".join(f"{v:.6f}" for v in x)
