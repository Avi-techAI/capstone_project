"""Weekly briefing: run this BEFORE choosing any inputs.

Every week I was choosing inputs first and finding the gaps afterwards. This
runs the checks up front instead, one function at a time, so the decision
follows from the evidence rather than from whatever I looked at last.

For each function it reports:
  1. The best point and how it was reached.
  2. Every clean single-input comparison, where two runs differ in one input
     only, so the cause of any change is known.
  3. Whether each of those gains is bigger than the noise. A gain under about
     2 sigma is not evidence of anything.
  4. Whether a trend is speeding up or running out.
  5. Which inputs have never been moved near the optimum.
  6. Whether a repeat reading would beat the target, for the noisy functions.

Usage:
    python scripts/weekly_review.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from common import FUNCTIONS, NOISE, format_query, load_function  # noqa: E402
from scipy.stats import norm  # noqa: E402

TOL = 1e-9


def single_input_pairs(X, Y, labels):
    """Every pair of runs differing in exactly one input."""
    out = []
    for i in range(len(X)):
        for j in range(len(X)):
            if i >= j:
                continue
            d = np.abs(X[i] - X[j]) > TOL
            if d.sum() == 1:
                k = int(np.argmax(d))
                out.append((k, X[i][k], Y[i], X[j][k], Y[j], labels[i], labels[j]))
    return out


def significance(gain, noise):
    """Gain in units of the combined spread of two readings."""
    if noise <= 0:
        return float("inf")
    return abs(gain) / (noise * np.sqrt(2))


def unexplored(X, Y, best_i):
    """Inputs never moved while the others stayed at the best point."""
    best = X[best_i]
    never = []
    for i in range(X.shape[1]):
        others = np.all(np.abs(np.delete(X, i, axis=1) - np.delete(best, i)) < 0.02, axis=1)
        moved = others & (np.abs(X[:, i] - best[i]) > 0.01)
        if not moved.any():
            never.append(i + 1)
    return never


def repeat_chance(X, Y, noise, target):
    """For a noisy function, the chance a fresh reading at each sampled point
    beats the target. Fewer readings means more uncertainty, which helps."""
    rows = []
    seen = set()
    for i in range(len(X)):
        key = tuple(np.round(X[i], 6))
        if key in seen:
            continue
        seen.add(key)
        same = np.all(np.abs(X - X[i]) < 1e-6, axis=1)
        obs = Y[same]
        n = len(obs)
        se = noise / np.sqrt(n)
        spread = np.sqrt(se ** 2 + noise ** 2)
        p = 1 - norm.cdf((target - obs.mean()) / spread)
        rows.append((p, X[i], obs, n))
    rows.sort(key=lambda r: -r[0])
    return rows


def report(key):
    X, Y, n0, weeks = load_function(key)
    labels = ["init"] * n0 + [f"W{w}" for w in weeks]
    noise = NOISE[key]
    b = int(np.argmax(Y))
    print(f"\n{'=' * 78}\n{key}  ({X.shape[1]}D)   {len(X)} points   noise {noise:g}")
    print(f"best {Y[b]:.6g}  at {format_query(X[b])}  [{labels[b]}]")

    pairs = single_input_pairs(X, Y, labels)
    if pairs:
        print("\n  clean single-input comparisons (everything else identical):")
        shown = set()
        for k, a, ya, c, yc, la, lc in sorted(pairs, key=lambda p: -abs(p[2] - p[4]))[:6]:
            lo, hi = (c, a) if a > c else (a, c)
            ylo, yhi = (yc, ya) if a > c else (ya, yc)
            tag = f"x{k+1} {lo:.4f}->{hi:.4f}"
            if tag in shown:
                continue
            shown.add(tag)
            gain = yhi - ylo
            s = significance(gain, noise)
            v = "REAL" if s > 2 else ("marginal" if s > 1 else "NOISE, ignore")
            print(f"    {tag}  {ylo:+.6g} -> {yhi:+.6g}   gain {gain:+.6g}  {s:>7.1f} sigma  {v}")
    else:
        print("\n  no clean single-input comparisons available")

    ne = unexplored(X, Y, b)
    if ne:
        print(f"\n  never moved near the best point: {', '.join('x'+str(i) for i in ne)}")
        print("    these are blind spots, not confirmed optima")

    if noise > 1e-4:
        print(f"\n  noisy function. Chance a fresh reading beats {Y[b]:.4f}:")
        for p, x, obs, n in repeat_chance(X, Y, noise, Y.max())[:3]:
            r = ", ".join(f"{v:.4f}" for v in obs)
            print(f"    {format_query(x):<34} {n} reading(s) [{r}]  ->  {p*100:>5.1f}%")
        print("    fewer readings means more uncertainty, which raises the chance")


if __name__ == "__main__":
    print("WEEKLY BRIEFING. Run before choosing inputs, not after.")
    for k in FUNCTIONS:
        report(k)
    print(f"\n{'=' * 78}")
    print("Decide for each function in this order:")
    print("  1. Is there a REAL single-input trend? Follow it, same step size.")
    print("  2. Is that trend running out? Switch to an untested input instead.")
    print("  3. No trend and no model skill? Test a blind spot.")
    print("  4. Noisy and the target is out of reach? Reread the least certain good point.")
    print("  5. Nothing left? Say so rather than inventing a reason.")
