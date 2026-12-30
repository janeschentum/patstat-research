"""Optional EPO TIP recovery for the two historical slope tests.
Use an existing ALL_vs_EP_standardized_pretrends.csv or ALL_vs_EP_monthly_counts.csv as argument.
With --query, run 59 monthly PATSTAT lookups on the current edition. Reruns resume from cached monthly totals.
Set Z17_RELEASE to a distinct tag if the PATSTAT edition changes. Only aggregate counts and tests are written.
The historical edition cannot be confirmed from a matching H01L check alone.
"""
from pathlib import Path
import sys,re,os,time
import pandas as pd
import numpy as np
from scipy.stats import norm,chi2
# Original matcher from PATSTAT_OECD_Revised_Biotech_vs_Controls_ALL_and_EPO.ipynb
OECD_BIOTECH_2018 = (
 'A01H1/00','A01H4/00','A01K67/00','A61K35/12-768',
 'A61K38/00','A61K39/00','A61K48/00','C02F3/34',
 'C07G11/00','C07G13/00','C07G15/00',
 'C07K4/00','C07K14/00','C07K16/00','C07K17/00','C07K19/00',
 'C12M','C12N','C12P','C12Q',
 'C40B10/00','C40B40/02','C40B40/06','C40B40/08','C40B50/06',
 'G01N27/327','G01N33/50','G01N33/53*','G01N33/54*','G01N33/55*',
 'G01N33/57*','G01N33/68','G01N33/74','G01N33/76','G01N33/78',
 'G01N33/88','G01N33/92','G06F19/10-24'
)
OECD_BIOTECH_2003 = (
 'A01H1/00','A01H4/00','A61K38/00','A61K39/00','A61K48/00',
 'C02F3/34','C07G11/00','C07G13/00','C07G15/00',
 'C07K4/00','C07K14/00','C07K16/00','C07K17/00','C07K19/00',
 'C12M','C12N','C12P','C12Q','C12S',
 'G01N27/327','G01N33/53','G01N33/54','G01N33/55','G01N33/57',
 'G01N33/68','G01N33/74','G01N33/76','G01N33/78','G01N33/88','G01N33/92'
)
assert len(OECD_BIOTECH_2018)==38, len(OECD_BIOTECH_2018)
assert len(OECD_BIOTECH_2003)==30

def norm_ipc(x):
    return re.sub(r'\s+', '', str(x).upper())

def ipc_match(symbol, entry):
    s, e = norm_ipc(symbol), norm_ipc(entry)
    if '-' in e:  # group interval, e.g. A61K35/12-768 or G06F19/10-24
        prefix, bounds = e.split('/', 1)
        start, stop = bounds.split('-',1)
        if not s.startswith(prefix+'/'): return False
        m = re.match(r'^'+re.escape(prefix)+r'/(\d+)',s)
        if not m: return False
        # WIPO main/subgroup encodings: accept code when its numerical subgroup falls in interval.
        # Strings longer than endpoint precision may represent children: scale to shared precision.
        digits=m.group(1)
        width=max(len(start),len(stop))
        numeric=int(digits[:width]) if len(digits)>=width else int(digits)
        return int(start)<=numeric<=int(stop)
    if e.endswith('*'):
        e=e[:-1]
        return s.startswith(e) and len(s[len(e):])<=1 and (not s[len(e):] or s[len(e):].isdigit())
    return s.startswith(e)

def is_biotech(symbol, entries=OECD_BIOTECH_2018):
    return any(ipc_match(symbol,e) for e in entries)

# Range and narrow-prefix regression tests (do not silently broaden boundaries).
assert ipc_match('A61K 35/120','A61K35/12-768')
assert not ipc_match('A61K 35/01','A61K35/12-768')
assert ipc_match('G06F 19/20','G06F19/10-24')
assert ipc_match('G06F 19/100','G06F19/10-24')
assert not ipc_match('G06F 19/30','G06F19/10-24')
assert ipc_match('G01N 33/531','G01N33/53*')
assert not ipc_match('G01N 33/5312','G01N33/53*')
assert not ipc_match('A61K 31/00','A61K38/00')
print('OECD biotechnology code entries: revised=',len(OECD_BIOTECH_2018),'historical=',len(OECD_BIOTECH_2003))
PHARMA_MAIN_GROUPS = ('6','9','31','33','35','36','38','39','40','41','45','47','48','49','50','51')
PHARMA_31_BINS = [(i,i+9) for i in range(0,100,10)]
CONTROL_NAMES = (['semiconductors','pharma_all_OECD'] +
    [f'A61K{x}' for x in PHARMA_MAIN_GROUPS] +
    [f'A61K31_{a:02d}_{z:02d}' for a,z in PHARMA_31_BINS] + ['A61K31_unbinned','A61K_other'])

def pharma_symbol(s):
    s=norm_ipc(s)
    return s.startswith('A61K') and not re.match(r'^A61K8(?:/|$)',s)

months=pd.date_range('2018-01-01','2022-11-01',freq='MS')
def one_month(raw,m):
    x=raw.assign(code=raw.ipc_class_symbol.map(norm_ipc))
    u=x.code.unique()
    flags=pd.DataFrame([(s,is_biotech(s),s.startswith('H01L'),pharma_symbol(s)) for s in u],columns=['code','bio','semi','rx'])
    z=x.merge(flags,on='code').groupby(['appln_id','appln_auth'],dropna=False)[['bio','semi','rx']].max().reset_index()
    ans=[]
    for scope,y in [('ALL',z),('EP',z[z.appln_auth=='EP'])]:
        for group,mask in [('biotech',y.bio),('semiconductors',y.semi&~y.bio),('pharma_all_OECD',y.rx&~y.bio&~y.semi)]:
            ans.append(dict(month=m,authority=scope,definition='biotech_oecd2018',group=group,count=int(mask.sum())))
    return pd.DataFrame(ans)
def cached_month(fetch,m,cache):
    f=cache/(m.strftime('%Y-%m')+'.csv')
    if f.exists():
        data=pd.read_csv(f,parse_dates=['month'])
    else:
        data=one_month(fetch(m),m)
    keys={(s,g) for s in ['ALL','EP'] for g in ['biotech','pharma_all_OECD','semiconductors']}
    if (len(data)!=6 or set(zip(data.authority,data.group))!=keys or not data.month.eq(m).all()
        or not data.definition.eq('biotech_oecd2018').all() or not data['count'].ge(10).all()):
        raise ValueError(f'Check incomplete results for {m} in {cache}')
    p=data.pivot(index='group',columns='authority',values='count')
    if not p.ALL.ge(p.EP).all():
        raise ValueError('EP exceeds ALL')
    if not f.exists():
        tmp=f.with_suffix('.tmp')
        data.to_csv(tmp,index=False)
        tmp.replace(f)
    return data

def query():
    from epo.tipdata.patstat import PatstatClient
    from epo.tipdata.patstat.database.models import TLS201_APPLN as A,TLS209_APPLN_IPC as I
    from sqlalchemy import func,or_
    client=PatstatClient(env='PROD')
    db=client.orm()
    code=func.upper(func.replace(I.ipc_class_symbol,' ',''))
    prefixes=sorted(set(e.split('/')[0] for e in OECD_BIOTECH_2018)|{'H01L','A61K'})
    tag=os.environ.get('Z17_RELEASE','unspecified')
    if not re.fullmatch('[a-zA-Z0-9_-]+',tag):raise ValueError('Use letters, digits, underscores or hyphens for Z17_RELEASE')
    cache=Path.home()/'Z17_aggregate_cache'/('v1_'+tag)
    cache.mkdir(parents=True,exist_ok=True)
    print('Monthly totals cache',cache,flush=True)
    def fetch(m):
        q=(db.query(A.appln_id,A.appln_auth,I.ipc_class_symbol).select_from(A).join(I,A.appln_id==I.appln_id)
           .filter(A.appln_filing_date>=m.date(),A.appln_filing_date<(m+pd.offsets.MonthBegin()).date(),
                   or_(*[code.like(p+'%') for p in prefixes])))
        for attempt in range(3):
            try:
                return client.df(q)
            except Exception:
                if attempt==2:raise
                if hasattr(db,'rollback'):db.rollback()
                time.sleep(2**(attempt+1))
    out=[]
    for j,m in enumerate(months,1):
        out.append(cached_month(fetch,m,cache))
        print(j,'of',len(months),m.strftime('%Y-%m'),flush=True)
    s=pd.concat(out,ignore_index=True)
    s.to_csv(DEST/'Table2_fresh_months.csv',index=False)
    return s
def model(y,X):
    pinv=np.linalg.pinv(X)
    b=pinv@y
    u=(y-X@b)[:,None]*X
    i=np.arange(len(y))
    W=np.maximum(0,1-np.abs(i[:,None]-i[None,:])/13)
    inv=pinv@pinv.T
    return b,inv@u.T@W@u@inv
def recompute(d):
    # Recreate archived stacked row order and HAC(12) convention solely for historical comparability.
    d=d.copy()
    d['month']=pd.to_datetime(d.month)
    out=[]
    for scope in ['ALL','EP']:
        z=d.loc[d.authority.eq(scope)&d.month.isin(months)].pivot(index='month',columns='group',values='count').loc[months]
        for c in ['semiconductors','pharma_all_OECD']:
            y=np.log1p(z[['biotech',c]].to_numpy(dtype=float).T.ravel())
            assert np.isfinite(y).all() and len(y)==118
            t=np.tile(np.arange(59),2)
            cal=np.eye(12)[t%12,1:]
            yr=np.eye(5)[t//12,1:]
            g=np.repeat([1.,0.],59)
            b,V=model(y,np.column_stack([np.ones(118),g,cal,t,g*t]))
            u,K=model(y,np.column_stack([np.ones(118),g,cal,yr,yr*g[:,None]]))
            w=u[-4:]@np.linalg.solve(K[-4:,-4:],u[-4:])
            out.append(dict(authority=scope,control=c,pretrend_p=2*norm.sf(abs(b[-1]/np.sqrt(V[-1,-1]))),year_joint_p=chi2.sf(w,4),pre_months=59))
    return pd.DataFrame(out)
DEST=Path.cwd()/'Z17_results'
def run(arg):
    DEST.mkdir(exist_ok=True)
    d=query() if arg=='--query' else pd.read_csv(arg)
    d=d[d.definition.eq('biotech_oecd2018')]
    if 'pretrend_p' not in d:d=recompute(d)
    d=d[d.control.isin(['semiconductors','pharma_all_OECD'])].copy()
    assert d.shape[0]==4 and d.pre_months.eq(59).all() and d[['pretrend_p','year_joint_p']].notna().all().all()
    a=d[d.control.eq('semiconductors')].set_index('authority').loc[['ALL','EP'],['pretrend_p','year_joint_p']]
    d['matches_H01L_at_4dp']=np.allclose(a,[[.2795,.1447],[.4551,.5021]],atol=.00005,rtol=0)
    d['source']='current PATSTAT rerun' if arg=='--query' else Path(arg).name
    d['edition_tag']=os.environ.get('Z17_RELEASE','unspecified') if arg=='--query' else 'archive'
    d=d[['authority','control','pretrend_p','year_joint_p','pre_months','matches_H01L_at_4dp','source','edition_tag']]
    d.to_csv(DEST/'Table2_recovery.csv',index=False)
    print('Results:',DEST/'Table2_recovery.csv')
    print(d.to_string(index=False))
if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('Pass a combined CSV path or --query to request a new TIP run.')
    run(sys.argv[1])
