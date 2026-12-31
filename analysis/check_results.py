from pathlib import Path
import pandas as pd,numpy as np
from scipy.stats import ttest_ind_from_stats
r=pd.read_csv(Path(__file__).resolve().parents[1]/'results/comparisons.csv').set_index('measure')
d=pd.read_csv(Path(__file__).resolve().parents[1]/'results/decomposition.csv').estimate
assert np.allclose(r.ai-r.human,r.difference) and np.allclose((r.ci_low+r.ci_high)/2,r.difference)
assert np.allclose(d[:2],r.difference.iloc[1:3]/2) and np.isclose(d[:3].sum(),d[3]) and np.isclose(d[3],r.difference.iloc[4])
for k in ['win','completion','delegate']:
 a=r.loc[k]; p=np.array([a.ai,a.human]); n=np.array([1025,959]); s=np.sqrt(p*(1-p)*n/(n-1))
 assert abs(ttest_ind_from_stats(p[0],s[0],n[0],p[1],s[1],n[1],equal_var=False).pvalue-a.p)<1e-10
print('Aggregate checks passed')
