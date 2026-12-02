"""Honest week by week test: for each week, train only on the starting data and the earlier weeks, then predict that week.
Run from the repository folder, giving the last week with an output:
    python scripts/honest_test.py 8
Results are saved to results/wf_8.json."""
import sys, os, json, warnings, numpy as np
warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
from common import rank_gauss, standardise, TRANSFORM, NOISE, load_submissions, load_function, results_path
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel as C, Matern, WhiteKernel, RBF, RationalQuadratic
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor, GradientBoostingRegressor
from sklearn.svm import SVR
from sklearn.neighbors import KNeighborsRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.linear_model import RidgeCV
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from scipy.stats import spearmanr
sub=load_submissions()
def load(k, upto=99):
    return load_function(k,upto,sub)
def gp(ker,d,nz): return GaussianProcessRegressor(kernel=C(1.,(1e-3,1e3))*ker+WhiteKernel(max(nz**2,1e-10),(1e-10,1.)),normalize_y=False,n_restarts_optimizer=2,random_state=0)
def models(d,nz):
    return {
 'GP-Matern'  : gp(Matern(np.ones(d),nu=2.5,length_scale_bounds=(.05,3.)),d,nz),
 'GP-Matern15': gp(Matern(np.ones(d),nu=1.5,length_scale_bounds=(.05,3.)),d,nz),
 'GP-RBF'     : gp(RBF(np.ones(d),length_scale_bounds=(.05,3.)),d,nz),
 'GP-RatQuad' : gp(RationalQuadratic(length_scale_bounds=(.05,3.)),d,nz),
 'RandomForest': RandomForestRegressor(n_estimators=150,random_state=0,n_jobs=-1),
 'ExtraTrees' : ExtraTreesRegressor(n_estimators=150,random_state=0,n_jobs=-1),
 'GradBoost'  : GradientBoostingRegressor(n_estimators=200,max_depth=3,learning_rate=.08,random_state=0),
 'SVR-RBF'    : make_pipeline(SVR(C=10.,gamma='scale',epsilon=.05)),
 'KNN-5'      : KNeighborsRegressor(n_neighbors=4,weights='distance'),
 'MLP-net'    : MLPRegressor(hidden_layer_sizes=(64,64),max_iter=1500,random_state=0,learning_rate_init=.01),
 'Poly2-Ridge': make_pipeline(PolynomialFeatures(2),RidgeCV(alphas=np.logspace(-4,3,30))),
}
names=list(models(2,0))
def prep(k,Y):
    z=rank_gauss(Y) if TRANSFORM[k]=='rank' else standardise(Y)
    nz=NOISE[k]/Y.std() if TRANSFORM[k]=='raw' else .05
    return z,nz
def walk(k, last):
    X,Y,n0,wk=load(k,last)
    res={n:[] for n in names}; ys=[]
    for j,w in enumerate(wk):
        if w==1: continue
        m=n0+j
        Xt,Yt=X[:m],Y[:m]; z,nz=prep(k,Yt)
        ys.append(Y[m])
        for n in names:
            mdl=models(X.shape[1],nz)[n]; mdl.fit(Xt,z)
            # map z prediction back to y ordering: compare via rank; store z-pred
            res[n].append(mdl.predict(X[m:m+1])[0])
    return np.array(ys),{n:np.array(v) for n,v in res.items()}
if __name__=='__main__':
    last=int(sys.argv[1])
    out={}
    for k in [f'F{i}' for i in range(1,9)]:
        ys,res=walk(k,last)
        sc={}
        for n in names:
            r=spearmanr(ys,res[n]).correlation; sc[n]=0. if np.isnan(r) else float(r)
        out[k]=sc
        print(k,len(ys),' '.join(f'{n[:9]}:{sc[n]:+.2f}' for n in names))
    print('overall', ' '.join(f'{n[:9]}:{np.mean([out[k][n] for k in out]):+.2f}' for n in names))
    json.dump(out,open(results_path(f'wf_{last}.json'),'w'),indent=1)
