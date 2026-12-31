"""Secondary analysis; source archive obtained separately from Winter (2025)."""
import argparse, zipfile, hashlib, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(); parser.add_argument('archive',type=Path); args=parser.parse_args()
assert hashlib.sha256(args.archive.read_bytes()).hexdigest()=="9ec35294fb96f6ae7ea1f6cb0fe3b16db5d767b0d4d70996a1ece57cec5a60af", 'Input differs from archived version; review before using.'
with zipfile.ZipFile(args.archive) as z:
    def read(s): return pd.read_csv(z.open(next(n for n in z.namelist() if n.endswith(s))),low_memory=False)
    a=read('S1_Data_Otree&Prolific.csv'); second=read('Study 2_allSessions.csv')
assert a.shape==(1988,198) and a['participant.code'].is_unique
for task in ['p1','p2','p3']:
    for field in ['score','answers','expected']:
        a[task+'_own_'+field]=pd.concat([a[f'main.{i}.player.{field}'].where(a[f'main.{i}.player.current_task']==task) for i in [2,3,4]],axis=1).bfill(axis=1).iloc[:,0]
    for field in ['score','outcome']+(['teammate_score','competitor_score'] if task=='p2' else ['decision'] if task=='p3' else []):
        a[task+'_'+field]=a[[f'main.{i}.player.{task}_{field}' for i in [2,3,4]]].bfill(axis=1).iloc[:,0]
for task in ['p1','p2']:
    reconstructed=[sum(i==j for i,j in zip(str(u),str(v))) for u,v in zip(a[task+'_own_answers'],a[task+'_own_expected'])]
    assert np.array_equal(reconstructed,a[task+'_own_score'])
assert np.array_equal(np.round((a.p2_own_score+a.p2_teammate_score)/2),a.p2_score)
assert np.array_equal(np.sign(a.p2_score-a.p2_competitor_score),a.p2_outcome)
raw=a.copy(); a=a.loc[a.Sex.ne('CONSENT_REVOKED')].copy()
a['win']=a.p2_outcome.eq(1).astype(int); a['delegate']=a.p3_decision.eq('pass').astype(int)
a['attempts']=a.p2_own_answers.fillna('').str.len(); a['accuracy']=a.p2_own_score/a.attempts.replace(0,np.nan); a['completion']=a.attempts.eq(5).astype(int); a['contrast']=a.p2_own_score-a.p1_own_score
h=a[a['participant.mode']=='humans']; b=a[a['participant.mode']=='bots']; assert len(h)+len(b)==len(a)
rows=[]
for v in ['p1_own_score','p2_own_score','p2_teammate_score','p2_competitor_score','p2_score','win','delegate','attempts','accuracy','completion','contrast']:
    x,y=b[v].dropna(),h[v].dropna(); t=stats.ttest_ind(x,y,equal_var=False); ci=t.confidence_interval(); sd=np.sqrt(((len(x)-1)*x.var()+(len(y)-1)*y.var())/(len(x)+len(y)-2)); rows.append([v,len(y),len(x),y.mean(),x.mean(),x.mean()-y.mean(),ci.low,ci.high,t.pvalue,(x.mean()-y.mean())/sd])
r=pd.DataFrame(rows,columns=['measure','n_human','n_ai','human','ai','difference','ci_low','ci_high','p','cohen_d']); r.to_csv(ROOT/'results/comparisons.csv',index=False)
cols=['p2_own_score','p2_teammate_score','p2_score']; x=b[cols].to_numpy(); y=h[cols].to_numpy()
def decomp(d): return np.array([d[0]/2,d[1]/2,d[2]-(d[0]+d[1])/2,d[2]])
obs=decomp(x.mean(0)-y.mean(0)); rng=np.random.default_rng(20261229); boot=np.array([decomp(x[rng.integers(len(x),size=len(x))].mean(0)-y[rng.integers(len(y),size=len(y))].mean(0)) for _ in range(10000)])
pd.DataFrame({'component':['human','counterpart','rounding','total'],'estimate':obs,'low':np.quantile(boot,.025,axis=0),'high':np.quantile(boot,.975,axis=0)}).to_csv(ROOT/'results/decomposition.csv',index=False)
first=raw[second.columns].set_index('participant.code').sort_index(); other=second.set_index('participant.code').sort_index(); same=first.index.equals(other.index); assert same
match=(first.eq(other)|(first.isna()&other.isna())).all(); audit={'study1_shape':[1988,198],'study2_shape':list(second.shape),'matching_ids':len(first),'different_columns':match.index[~match].tolist(),'score_checks':1988,'sessions':int(a['session.code'].nunique()),'age_summary_valid_18_100':pd.to_numeric(a.Age,errors='coerce').where(lambda x:x.between(18,100)).describe().to_dict(),'excluded_consent_marker':int(raw.Sex.eq('CONSENT_REVOKED').sum()),'sex_counts':a.Sex.value_counts().to_dict()}; (ROOT/'results/integrity.json').write_text(json.dumps(audit,indent=2))
fig,ax=plt.subplots(figsize=(7,3.5)); sub=r.set_index('measure').loc[['p2_own_score','p2_teammate_score','p2_score']]; pos=np.arange(3); ax.barh(pos-.18,sub.human,.34,label='Human condition',color='#52677b'); ax.barh(pos+.18,sub.ai,.34,label='AI condition',color='#16857d'); ax.set_yticks(pos,['Own contribution','Assigned counterpart','Combined score']); ax.invert_yaxis(); ax.set_xlim(0,5); ax.set_xlabel('Mean score (0–5)'); ax.legend(loc='lower right',frameon=False); fig.tight_layout(); fig.savefig(ROOT/'figures/scores.png',dpi=180); plt.close(fig)
fig,ax=plt.subplots(figsize=(7,3)); ax.errorbar(obs,np.arange(4),xerr=[obs-np.quantile(boot,.025,axis=0),np.quantile(boot,.975,axis=0)-obs],fmt='o',color='#16857d',capsize=4); ax.axvline(0,color='gray',ls='--'); ax.set_yticks(range(4),['Own contribution','Counterpart','Rounding','Total']); ax.invert_yaxis(); ax.set_xlabel('AI minus human (points); bootstrap 95% intervals'); fig.tight_layout(); fig.savefig(ROOT/'figures/decomposition.png',dpi=180); plt.close(fig)
print('PASS: input hash, score reconstruction, outcome reconstruction, study ID comparison; aggregate results written.')
