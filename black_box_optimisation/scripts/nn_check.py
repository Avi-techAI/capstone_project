"""Neural network check on the data I had when I chose Week 4 (initial data plus Weeks 1 to 3).
1. Regression surrogates: leave one out Spearman for linear regression, GP (Matern 2.5 ARD), and an
   ensemble of 10 small neural networks (one hidden layer, 16 tanh units).
2. Input gradients of the network at my best point before Week 4, computed by backpropagation.
3. Classification framing (top 25% = good): leave one out balanced accuracy for logistic regression,
   RBF SVM and a neural network classifier.
Run from the repository folder:
    python scripts/nn_check.py"""
import os, sys, warnings, numpy as np
from scipy.stats import spearmanr, rankdata
from sklearn.neural_network import MLPRegressor, MLPClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.svm import SVC
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, WhiteKernel, ConstantKernel as C
from sklearn.metrics import balanced_accuracy_score
warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
from common import INITIAL, load_submissions
B = INITIAL + os.sep
S = load_submissions()['functions']
RANK = {1, 3, 5, 7}  # transform chosen in Week 4 by leave one out Spearman

def nets(X, y, seeds=range(10)):
    return [MLPRegressor(hidden_layer_sizes=(16,), activation='tanh', solver='lbfgs', alpha=1e-2, max_iter=5000, random_state=s).fit(X, y) for s in seeds]

def grad(m, x):  # backpropagation through one tanh layer
    h = np.tanh(x @ m.coefs_[0] + m.intercepts_[0])
    return (m.coefs_[0] * (1 - h**2)) @ m.coefs_[1][:, 0]

def gp(X, y):
    d = X.shape[1]
    k = C(1.0) * Matern(np.ones(d) * 0.5, (0.05, 3.0), nu=2.5) + WhiteKernel(1e-3, (1e-6, 1e-1))
    return GaussianProcessRegressor(k, normalize_y=True, n_restarts_optimizer=2, random_state=0).fit(X, y)

for k in range(1, 9):
    F = S[f'F{k}']['weeks']
    X = np.load(B + f'function_{k}/initial_inputs.npy'); y = np.load(B + f'function_{k}/initial_outputs.npy')
    X = np.vstack([X] + [F[w]['input'] for w in '123']); y = np.append(y, [F[w]['output'] for w in '123'])
    t = rankdata(y) / len(y) if k in RANK else (y - y.mean()) / y.std()
    n = len(y); p = {'lin': [], 'gp': [], 'nn': []}
    for i in range(n):
        m = np.arange(n) != i
        p['lin'].append(LinearRegression().fit(X[m], t[m]).predict(X[i:i+1])[0])
        p['gp'].append(gp(X[m], t[m]).predict(X[i:i+1])[0])
        p['nn'].append(np.mean([e.predict(X[i:i+1])[0] for e in nets(X[m], t[m], range(5))]))
    sp = {a: spearmanr(t, p[a])[0] for a in p}
    # gradients at best point before Week 4
    b = X[np.argmax(y)]; E = nets(X, t); G = np.array([grad(e, b) for e in E])
    g = G.mean(0); agree = (np.sign(G) == np.sign(g)).mean(0)
    move = np.array(F['4']['input']) - b
    # classification framing
    lab = (y >= np.quantile(y, 0.75)).astype(int); ba = {}
    for name, mk in [('logreg', lambda: LogisticRegression(C=1.0, max_iter=2000)),
                     ('svm', lambda: SVC(kernel='rbf', C=1.0, gamma='scale')),
                     ('nnc', lambda: MLPClassifier(hidden_layer_sizes=(16,), activation='tanh', solver='lbfgs', alpha=1e-2, max_iter=5000, random_state=0))]:
        pr = []
        for i in range(n):
            m = np.arange(n) != i
            pr.append(mk().fit(X[m], lab[m]).predict(X[i:i+1])[0])
        ba[name] = balanced_accuracy_score(lab, pr)
    print(f"F{k} n={n} LOO Spearman lin {sp['lin']:.2f} gp {sp['gp']:.2f} nn {sp['nn']:.2f} | "
          f"class BA logreg {ba['logreg']:.2f} svm {ba['svm']:.2f} nn {ba['nnc']:.2f}")
    print('   best x', np.round(b, 3), 'grad', np.round(g, 2), 'agree', np.round(agree, 1))
    print('   W4 move', np.round(move, 3), 'grad.move', round(float(g @ move), 3), 'W4 out', F['4']['output'], 'best before', y.max())
