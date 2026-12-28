"""AIPat vs AIPD on fixed ALL representatives. Run from repository root.

Python 3.11: pip install aipd==0.1.0 pandas==2.2.3
aipd download
aipd verify
python Z11_aipd.py /path/to/private/run

Use a fresh folder outside Git. First run writes plan.csv. Supply reps.csv
(one row per scored ALL representative, integer appln_id, docdb_family_id,
field as WIPO number, quarter e.g. 2018Q1, appln_auth, ai_score in [0,1]).
Run again for sample.csv. Supply english.jsonl, one JSON object per available
sampled application with appln_id, language "en", abstract and claims (ordered
list of strings, same publication). Omit unavailable documents. Run again.
No text is uploaded. scores.csv is resumable for unchanged inputs.

agreement.csv gives population-weighted cells wAB (A=AIPat, B=AIPD).
Field or year 0 denotes pooled observations. Slopes and biotech minus donor
contrasts are descriptive percentage points/year, without significance tests.
Copy validation.csv to Z10_private for the quarterly sensitivity analysis.

AIPD 2024.02 https://huggingface.co/AI-For-Business-UTK/aipd
Method https://doi.org/10.1007/s10961-025-10189-8
Any category >= .5 defines AI. Scores are not calibrated probabilities.
English US text is the training domain. Assess US separately. Agreement is
not accuracy or proof of independent training labels. Weighted estimates
describe matched records only. Review coverage before generalizing.
"""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
import pandas as pd

keys = ['field','quarter','positive']
cats = 'ml evo nlp speech vision planning kr hardware'.split()


def plan():
    x = pd.read_csv('Z7_repo_bound_outputs/02_quarterly_panel.csv').query("scope=='ALL'").copy()
    x.field = x.field.astype(int)
    assert len(x)==168 and x.n_scored.sum()==7094735
    p = pd.concat([x.assign(positive=True,N=x.n_positive,cap=10),
                   x.assign(positive=False,N=x.n_scored-x.n_positive,cap=40)])
    p['draw'] = p[['N','cap']].min(axis=1)
    return p[keys+['N','draw']].sort_values(keys)


def draw(path,p):
    x = pd.read_csv(path,usecols=['appln_id','docdb_family_id','field','quarter','appln_auth','ai_score'])
    if (x.isna().any().any() or x.appln_id.duplicated().any()
            or x.docdb_family_id.duplicated().any() or not x.ai_score.between(0,1).all()):
        raise ValueError('Check representative uniqueness, missing values and score range')
    x['positive'] = x.ai_score >= .5
    x = x.sort_values('appln_id')
    sizes = x.groupby(keys).size()
    expected = p.set_index(keys).N
    if not sizes.equals(expected[expected>0].sort_index()):
        raise ValueError('Population counts differ from Z7 by field, quarter or AIPat status')
    rng = np.random.default_rng(20241224)
    pieces = []
    for k,g in x.groupby(keys):
        n = min(len(g),10 if k[-1] else 40)
        pieces.append(g.sample(n, random_state=rng).assign(weight=len(g)/n))
    return pd.concat(pieces,ignore_index=True)


def score(folder,sample):
    from aipd import PatentPredictor
    ids = set(sample.appln_id)
    docs = {}
    with (folder/'english.jsonl').open() as f:
        for line in f:
            d = json.loads(line)
            i = int(d['appln_id'])
            if (i not in ids or i in docs or d['language']!='en' or
                    not isinstance(d['claims'],list) or not d['claims'] or
                    not all(isinstance(t,str) and t.strip() for t in [d['abstract'],*d['claims']])):
                raise ValueError(f'Invalid or duplicate text for {i}')
            docs[i] = dict(id=str(i),abstract=d['abstract'],claims=d['claims'])
    if not docs:
        raise ValueError('No matched documents')
    cache = folder/'scores.csv'
    hashes = {i:hashlib.sha256(json.dumps(d).encode()).hexdigest() for i,d in docs.items()}
    old = pd.read_csv(cache) if cache.exists() else pd.DataFrame(columns=['appln_id','digest'])
    if any(hashes.get(i)!=h for i,h in zip(old.appln_id,old.digest)):
        raise ValueError('Text changed. Use a fresh run folder')
    todo = sorted(set(docs)-set(old.appln_id))
    if todo:
        model = PatentPredictor(offline=True,model_version='2024.02',batch_size=4)
        for start in range(0,len(todo),32):
            batch = todo[start:start+32]
            results = model.predict_batch([docs[i] for i in batch])
            rows = [dict(appln_id=i,digest=hashes[i],**r.scores)
                    for i,r in zip(batch,results,strict=True)]
            pd.DataFrame(rows).to_csv(cache,mode='a',header=not cache.exists(),index=False)
    s = pd.read_csv(cache)
    if set(s.appln_id)!=set(docs) or not s[cats].apply(lambda v:v.between(0,1)).all().all():
        raise ValueError('Incomplete scores')
    return sample.merge(s,on='appln_id',how='left',validate='1:1')


def agreement(g):
    a,b,w = g.positive,g.aipd,g.weight
    cells = {f'w{u}{v}':w[(a==u)&(b==v)].sum() for u in (0,1) for v in (0,1)}
    pa,pb = np.average(a,weights=w),np.average(b,weights=w)
    observed = np.average(a==b,weights=w)
    chance = pa*pb+(1-pa)*(1-pb)
    return dict(n=len(g),**cells,AIPat=100*pa,AIPD=100*pb,gap=100*(pb-pa),
                agreement=observed,kappa=(observed-chance)/(1-chance) if chance<1 else np.nan)


def report(d,folder):
    d['year'] = d.quarter.str[:4].astype(int)
    d['matched'] = d.ml.notna()
    d['matched_weight'] = d.weight*d.matched
    c = d.groupby(['field','year','appln_auth','positive']).agg(
        sampled=('matched','size'),matched=('matched','sum'),population_est=('weight','sum'),
        matched_est=('matched_weight','sum')).reset_index()
    c.to_csv(folder/'coverage.csv',index=False)
    m = d[d.matched].copy()
    m['aipd'] = m[cats].max(axis=1)>=.5
    rows = []
    for scope,g in [('ALL',m),('US',m[m.appln_auth=='US'])]:
        if g.empty:
            continue
        rows.append(dict(scope=scope,field=0,year=0,**agreement(g)))
        for f,x in g.groupby('field'):
            rows.append(dict(scope=scope,field=f,year=0,**agreement(x)))
            for y,z in x.groupby('year'):
                rows.append(dict(scope=scope,field=f,year=y,**agreement(z)))
    table = pd.DataFrame(rows)
    table.to_csv(folder/'agreement.csv',index=False)
    # Descriptive equal-year OLS for complete seven-year series only.
    trends = []
    for (scope,f),g in table.query('year>0').groupby(['scope','field']):
        if set(g.year)!=set(range(2018,2025)):
            continue
        for metric in ['AIPat','AIPD','gap']:
            beta = np.polyfit(g.year-2021,g[metric],1)[0]
            trends.append(dict(scope=scope,field=f,metric=metric,pp_year=beta))
    pd.DataFrame(trends,columns=['scope','field','metric','pp_year']).to_csv(folder/'slopes.csv',index=False)
    comparisons = []
    for scope in ['ALL','US']:
        t = pd.DataFrame(trends,columns=['scope','field','metric','pp_year'])
        w = t[t.scope==scope].pivot(index='field',columns='metric',values='pp_year')
        if 15 not in w.index:
            continue
        donors = w.drop(index=15)
        if len(donors)==5:
            donors.loc['equal_five'] = donors.mean()
            donors.loc['equal_four'] = donors.loc[[8,1,27,35]].mean()
        for donor,row in donors.iterrows():
            a,b = (w.loc[15]-row)[['AIPat','AIPD']]
            comparisons.append(dict(scope=scope,benchmark=donor,AIPat=a,AIPD=b,
                                    change=b-a,same_direction=np.sign(a)==np.sign(b)))
    pd.DataFrame(comparisons,columns=['scope','benchmark','AIPat','AIPD','change',
                                     'same_direction']).to_csv(folder/'biotech_gaps.csv',index=False)
    m.assign(app_id=m.appln_id,bert_score=m[cats].max(axis=1))[
        ['app_id','field','quarter','ai_score','bert_score','weight']].to_csv(folder/'validation.csv',index=False)


def main(folder):
    folder.mkdir(parents=True,exist_ok=True)
    p = plan()
    p.to_csv(folder/'plan.csv',index=False)
    print('Planned sample',p.draw.sum(),'from',p.N.sum(),'scored families')
    if not (folder/'reps.csv').exists():
        return print('Awaiting reps.csv')
    s = draw(folder/'reps.csv',p)
    s.to_csv(folder/'sample.csv',index=False)
    if not (folder/'english.jsonl').exists():
        return print('Awaiting english.jsonl')
    report(score(folder,s),folder)


if __name__=='__main__':
    main(Path(sys.argv[1]))
