"""Hyperparameter check for my neural network surrogate, on the data I had when I chose Week 4
(initial data plus Weeks 1 to 3). One change at a time from the baseline used in nn_check.py
(one hidden layer of 16 tanh units, L-BFGS, L2 penalty alpha 0.01).
Score: leave one out Spearman of the 5 seed ensemble mean, and seed disagreement
(mean standard deviation across seeds of the held out predictions, divided by the spread of the outputs).
Run from the repository folder, naming the functions to test (default 4 7 8):
    python scripts/hp_check.py 4 7 8"""
import os, sys, warnings, numpy as np
from scipy.stats import spearmanr, rankdata
from sklearn.neural_network import MLPRegressor
warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
from common import INITIAL, load_submissions
B = INITIAL + os.sep; S = load_submissions()['functions']
RANK = {1, 3, 5, 7}
base = dict(hidden_layer_sizes=(16,), activation='tanh', solver='lbfgs', alpha=1e-2, max_iter=5000)
adam = dict(base, solver='adam', learning_rate_init=0.01, max_iter=3000)
SET = [('Baseline (L-BFGS)', base),
       ('Adam, learning rate 0.01', adam),
       ('Adam, learning rate 0.001', dict(adam, learning_rate_init=0.001)),
       ('Adam, learning rate 0.1', dict(adam, learning_rate_init=0.1)),
       ('alpha 0.0001 (weak penalty)', dict(base, alpha=1e-4)),
       ('alpha 1 (strong penalty)', dict(base, alpha=1.0)),
       ('Width 4', dict(base, hidden_layer_sizes=(4,))),
       ('Width 64', dict(base, hidden_layer_sizes=(64,))),
       ('Two layers of 16', dict(base, hidden_layer_sizes=(16, 16))),
       ('ReLU activation', dict(base, activation='relu'))]
FUN = [int(a) for a in sys.argv[1:]] or [4, 7, 8]
for k in FUN:
    F = S[f'F{k}']['weeks']
    X = np.load(B + f'function_{k}/initial_inputs.npy'); y = np.load(B + f'function_{k}/initial_outputs.npy')
    X = np.vstack([X] + [F[w]['input'] for w in '123']); y = np.append(y, [F[w]['output'] for w in '123'])
    t = rankdata(y) / len(y) if k in RANK else (y - y.mean()) / y.std()
    sc = t.std(); n = len(y)
    for name, cfg in SET:
        P = np.zeros((5, n)); it = []
        for i in range(n):
            m = np.arange(n) != i
            for s in range(5):
                net = MLPRegressor(random_state=s, **cfg).fit(X[m], t[m])
                P[s, i] = net.predict(X[i:i+1])[0]; it.append(net.n_iter_)
        print(f"F{k} n={n} {name:30s} rho {spearmanr(t, P.mean(0))[0]:.2f}  seed sd {P.std(0).mean()/sc:.2f}  iters {int(np.median(it))}", flush=True)
