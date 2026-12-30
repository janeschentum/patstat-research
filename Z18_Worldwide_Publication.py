"""Run from TIP with python Z18_Worldwide_Publication.py or %run in Jupyter.
No scores, sequence listings or AI classifications are needed. Reuses the complete Z13 membership cache.
Only aggregate outputs enter Z18_results. Private checkpoints stay in ~/Z18_private.
Change Z18_RELEASE when switching PATSTAT editions. The default edition is unverified.
"""
import os,json,hashlib,time,zipfile,gc
from datetime import date
from pathlib import Path
import pandas as pd
import numpy as np
from matplotlib.figure import Figure

FIELDS=[15,8,16,1,27,35]
REFERENCE='2cf4f4d60d4234cc6187bb44ce232b26e1820d1d32fce53ed6a267a61719e7a6'
TAG=os.environ.get('Z18_RELEASE','unspecified')
Z13=Path(os.environ.get('Z18_MEMBERSHIP',str(Path.home()/'Z13_WIPO_cache/original_Patstat_2018_2024_v1')))
CACHE=Path.home()/'Z18_private'/hashlib.sha256(('world_v1_'+TAG).encode()).hexdigest()[:14]
OUT=Path.cwd()/'Z18_results'
BATCH=int(os.environ.get('Z18_BATCH','9000'))
CUT=pd.Timestamp('2026-09-09')
KEY='docdb_family_id'
def check(ok,why):
    if not ok: raise ValueError(why)
def z13files():
    tag=hashlib.sha256(json.dumps({'v':1,'dates':['2018-01-01','2024-12-31'],'fields':FIELDS,'parts':32},sort_keys=True).encode()).hexdigest()[:12]
    return [Z13/f'apps_{tag}_{i:03}.parquet' for i in range(32)]
def anchors(path,i):
    a=pd.read_parquet(path,columns=['appln_id',KEY,'appln_filing_date','appln_auth','bits'])
    a['appln_filing_date']=pd.to_datetime(a.appln_filing_date)
    check(a.appln_id.is_unique and a.bits.between(1,63).all() and (a[KEY]%32==i).all(),'Bad Z13 partition')
    a=a.sort_values(['appln_filing_date','appln_id'])
    def pick(g,scope):
        x=g.drop_duplicates(KEY).copy()
        x['field']=np.select([(x.bits.astype(int)&(1<<j))!=0 for j in range(6)],FIELDS,default=0).astype('int8')
        x['scope']=scope
        return x.drop(columns='bits')
    return pd.concat([pick(a,'ALL'),pick(a[a.appln_auth=='EP'],'EP')],ignore_index=True)
def audit(paths):
    rows=[]
    for i,f in enumerate(paths):
        a=anchors(f,i)
        a['quarter']=a.appln_filing_date.dt.to_period('Q').astype(str)
        rows.append(a.groupby(['scope','field','quarter']).size().rename('n_families'))
    v=pd.concat(rows).groupby(level=[0,1,2]).sum().reset_index().sort_values(['scope','field','quarter'])
    check(hashlib.sha256(v.to_csv(index=False,lineterminator='\n').encode()).hexdigest()==REFERENCE,
          'Z13 differs from the 336 ALL/EP field-quarter cells. Do not mix samples.')
    print('Verified 7,426,370 worldwide families and 327,312 overlapping EP families.',flush=True)
    return v

def connection():
    from epo.tipdata.patstat import PatstatClient
    from epo.tipdata.patstat.database.models import TLS201_APPLN as A
    from sqlalchemy import case,func
    client=PatstatClient(env='PROD')
    db=client.orm()
    # EPO PATSTAT Global, TLS201 EARLIEST_PUBLN_DATE is the earliest TLS211 date per application.
    # This definition includes gazette announcements. Remove the 9999 sentinel in SQL before pandas conversion.
    def valid(col):
        return case((col.between(date(1800,1,1),CUT.date()),col),else_=None)
    def fetch(ids):
        q=db.query(A.docdb_family_id,A.appln_id,A.appln_auth,A.docdb_family_size,
                   valid(A.appln_filing_date).label('filed'),valid(A.earliest_publn_date).label('published')).select_from(A)
        # No restriction by technology, filing office, application kind or filing year on family members.
        return client.df(q.filter(A.docdb_family_id.in_(ids)))
    latest=client.df(db.query(func.max(A.earliest_publn_date).label('latest')).select_from(A).filter(
            A.earliest_publn_date.between(date(1800,1,1),CUT.date())))
    last=pd.Timestamp(latest.iloc[0,0])
    check(pd.notna(last),'Could not determine latest eligible publication date')
    return fetch,db,last

def reduce_family(x,raw):
    d=raw.copy()
    d.columns=d.columns.str.lower()
    for c in [KEY,'appln_id','docdb_family_size']:
        d[c]=pd.to_numeric(d[c],errors='raise').astype('int64')
    for c in ['filed','published']:d[c]=pd.to_datetime(d[c],errors='raise')
    check(d.appln_id.is_unique and set(d[KEY])==set(x[KEY]),'Missing or extra families in PATSTAT response')
    d['appln_auth']=d.appln_auth.astype(str).str.strip().str.upper()
    g=d.groupby(KEY,sort=False)
    check(g.appln_id.transform('size').eq(d.docdb_family_size).all(),'Incomplete DOCDB members. Check release or reduce batch size.')
    fam=g.agg(first_filing=('filed','min'),first_world=('published','min'),members=('appln_id','size'),dated=('published','count'))
    # Keep one worldwide and, where applicable, one EP anchor. Never add their denominators together.
    v=x.merge(d[['appln_id',KEY,'appln_auth','filed','published']],on=['appln_id',KEY,'appln_auth'],how='left',validate='m:1')
    check(v.appln_filing_date.eq(v.filed).all(),'Representative ID, family, date or office changed. Verify PATSTAT edition.')
    v=v.join(fam,on=KEY,validate='m:1')
    check((v.first_filing<=v.filed).all() and (v.published.isna()|(v.first_world<=v.published)).all(),'Family dates inconsistent')
    v['scope']=pd.Categorical(v.scope,categories=['ALL','EP'])
    v['appln_auth']=np.where(v.appln_auth=='CN','CN','OTHER')
    v['appln_auth']=pd.Categorical(v.appln_auth,categories=['CN','OTHER'])
    return v.drop(columns=['appln_filing_date','appln_id'])
def process(x,fetch,db,folder):
    folder.mkdir(exist_ok=True,parents=True)
    x=x.sort_values([KEY,'scope']).reset_index(drop=True)
    ids=x[KEY].unique()
    # Keep both scope rows of a family in the same batch.
    starts=np.searchsorted(x[KEY].to_numpy(),ids[::BATCH]).tolist()+[len(x)]
    files=[]
    for i,(l,r) in enumerate(zip(starts,starts[1:])):
        block=x.iloc[l:r]
        sig=hashlib.sha256(pd.util.hash_pandas_object(block,index=False).values.tobytes()).hexdigest()[:24]
        f=folder/(sig+'.parquet')
        if not f.exists():
            def request(part):
                try:
                    raw=fetch(part[KEY].drop_duplicates().astype('int64').tolist())
                    return reduce_family(part,raw)
                except Exception as exc:
                    if hasattr(db,'rollback'):db.rollback()
                    if part[KEY].nunique()<=1500 or not isinstance(exc,ValueError):raise
                    mid=part[KEY].unique()[part[KEY].nunique()//2]
                    return pd.concat([request(part[part[KEY]<mid]),request(part[part[KEY]>=mid])],ignore_index=True)
            for attempt in range(3):
                try:
                    piece=request(block)
                    break
                except Exception:
                    if attempt==2:raise
                    time.sleep(3*(attempt+1))
            tmp=f.with_suffix('.partial.parquet')
            piece.to_parquet(tmp,index=False)
            tmp.replace(f)
        files.append(f)
        if i%10==0:print('   batch',i+1,'of',len(starts)-1,flush=True)
    return files

def summarize(v,scope,area,clock,year,last):
    start=v.first_filing if clock=='family' else v.filed
    event=v.published if clock=='own_record' else v.first_world
    # Earliest recorded publication may predate a later representative. Keep this as a separate outcome.
    before=event<start
    valid=event.notna()&~before
    invalid=before if clock!='representative' else event.notna()&v.first_world.lt(v.first_filing)
    days=(event-start).dt.days
    row=dict(scope=scope,group=area,clock=clock,year=year,n=len(v),no_date=int(event.isna().sum()),
             earlier_than_start=int(before.sum()),nonnegative=int(valid.sum()),
             earlier_than_own=int((v.first_world<v.published).sum()),world_only=int((v.published.isna()&v.first_world.notna()).sum()))
    assert row['n']==row['no_date']+row['earlier_than_start']+row['nonnegative']
    for pct in [25,50,75,90]:
        row['p%d_months'%pct]=days[valid].quantile(pct/100)*12/365.25
    for name,offset in [('12m',pd.DateOffset(months=12)),('18m',pd.DateOffset(months=18)),('548d',pd.Timedelta(days=548)),('24m',pd.DateOffset(months=24)),('36m',pd.DateOffset(months=36))]:
        deadline=start+offset
        mature=deadline<=last
        n=int(mature.sum())
        observed=int((mature&~invalid&event.le(deadline)).sum())
        row['invalid_'+name]=int((mature&invalid).sum())
        # Includes first publications already visible before a later filing. Missing dates stay in the denominator.
        row['mature_'+name]=n
        row['observed_'+name]=observed
        row['observed_pct_'+name]=100*observed/n if n else np.nan
        row['later_'+name]=int((mature&event.gt(deadline)).sum())
        row['undated_'+name]=int((mature&event.isna()).sum())
        assert n==observed+row['later_'+name]+row['undated_'+name]+row['invalid_'+name]
    return row
def summaries(full,last):
    rows=[];hist=[]
    for scope,s in full.groupby('scope',observed=True):
        areas={'all':s,'biotech':s[s.field==15]}
        if scope=='ALL':
            areas.update({'CN_first':s[s.appln_auth=='CN'],'non_CN_first':s[s.appln_auth!='CN']})
        for area,v in areas.items():
            if v.empty:continue
            for clock in ['family','representative','own_record']:
                rows.append(summarize(v,scope,area,clock,'all',last))
                key=v.first_filing.dt.year if clock=='family' else v.filed.dt.year
                for year,g in v.groupby(key.where(key>=2018,2017)):
                    rows.append(summarize(g,scope,area,clock,'pre2018' if year==2017 else str(year),last))
            days=(v.first_world-v.first_filing).dt.days
            band=pd.cut(days,[-np.inf,-1,0,90,183,365,548,730,1095,np.inf],
                labels=['negative','same_day','1-90','91-183','184-365','366-548','549-730','731-1095','1096+'])
            for k,n in band.cat.add_categories('no_date').fillna('no_date').value_counts(sort=False).items():
                hist.append(dict(scope=scope,group=area,days=k,n=n))
    return pd.DataFrame(rows),pd.DataFrame(hist)

def plot(a):
    fig=Figure(figsize=(11,4.7))
    ax,b=fig.subplots(1,2)
    fig.subplots_adjust(bottom=.24,top=.75,wspace=.31,left=.075,right=.975)
    fig.text(.07,.91,'First recorded publication worldwide',color='#173752',weight='bold',size=17)
    for scope,g,label,c in [('ALL','all','Worldwide','#135EA8'),('ALL','biotech','Biotechnology','#D0691F'),('EP','all','EP sample','#008573')]:
        v=a[(a.scope==scope)&(a.group==g)&(a.clock=='family')&a.year.isin([str(x) for x in range(2018,2025)])]
        x=v.year.astype(int)
        ax.plot(x,v.p50_months,'o-',label=label,c=c)
        b.plot(x,v.observed_pct_12m,'o-',c=c)
    for p,title in [(ax,'Median months from earliest family filing'),(b,'Recorded by 12 months (% of eligible families)')]:
        p.set_title(title,loc='left',fontsize=11,fontweight='bold')
        p.grid(axis='y',color='#d8e2eb');p.spines[['top','right']].set_visible(False)
        p.set_xticks(range(2018,2025));p.tick_params(labelsize=9)
    b.set_ylim(0,100);ax.set_ylim(bottom=0);ax.axhline(18,ls=':',lw=1,c='#65798b')
    fig.legend(*ax.get_legend_handles_labels(),loc='lower center',bbox_to_anchor=(.5,.075),ncol=3,frameon=False)
    fig.text(.07,.04,'Filing year of earliest member. Medians use observed nonnegative lags. Recent cohorts have shorter follow-up. EP overlaps the worldwide sample.',size=8.6)
    fig.savefig(OUT/'Z18_first_worldwide_publication.pdf')
def main():
    check(BATCH>0,'Z18_BATCH must be positive')
    paths=z13files()
    check(all(p.exists() for p in paths),f'Point Z18_MEMBERSHIP to the directory containing the 32 Z13 app files. Checked {Z13}')
    ref=audit(paths)
    fetch,db,last=connection()
    root=CACHE/last.strftime('%Y%m%d')
    files=[]
    for i,p in enumerate(paths):
        print('Z18 partition',i+1,'of 32',flush=True)
        files+=process(anchors(p,i),fetch,db,root)
    # Read a compact subset for aggregate calculations. All member identifiers stay in the private cache.
    v=pd.concat([pd.read_parquet(f,columns=['scope','field','appln_auth','filed','published','first_filing','first_world']) for f in files],ignore_index=True)
    v['appln_auth']=v.appln_auth.astype('category')
    v['scope']=v.scope.astype('category')
    got=v.groupby(['scope','field',v.filed.dt.to_period('Q').astype('category').rename('quarter')],observed=True).size().rename('n_families').reset_index()
    got['quarter']=got.quarter.astype(str)
    check(len(got)==len(ref) and got.merge(ref,on=['scope','field','quarter','n_families'],validate='1:1').shape[0]==len(ref),'Final cohort reconciliation failed')
    print('Computing distributions and follow-up diagnostics',flush=True)
    a,h=summaries(v,last)
    OUT.mkdir(exist_ok=True,parents=True)
    a.to_csv(OUT/'Z18_lag_summary.csv',index=False)
    h.to_csv(OUT/'Z18_lag_distribution.csv',index=False)
    ref.to_csv(OUT/'Z18_cohort_check.csv',index=False)
    (OUT/'Z18_run.json').write_text(json.dumps(dict(edition_tag=TAG,cutoff=str(CUT.date()),last_eligible_record=str(last.date()),count_hash=REFERENCE,
        source='TLS201 minimum earliest_publn_date across all members, includes gazette records',unit='One DOCDB family per scope',
        family='Earliest member filing to first worldwide record. No date is inferred for undated families. Do not treat data coverage as a reporting guarantee.',
        representative='Thesis representative filing to first worldwide record. Pre-existing records enter the availability rate but not duration quantiles.',
        own_record='Representative filing to its own earliest record. In EP this can follow a WO record.',
        followup='Horizon denominators require follow-up through the anniversary. Latest date is an upper bound only. Medians are conditional on observed nonnegative duration.',
        caveat='Selection into PATSTAT and the six-field panel precludes inference about all filings that never become visible.'),indent=2))
    plot(a)
    outputs=['Z18_lag_summary.csv','Z18_lag_distribution.csv','Z18_cohort_check.csv','Z18_run.json','Z18_first_worldwide_publication.pdf']
    with zipfile.ZipFile(OUT/'Z18_aggregate.zip','w',zipfile.ZIP_DEFLATED) as z:
        for name in outputs:z.write(OUT/name,name)
    print(a[(a.year=='all')&(a.group=='all')][['scope','clock','n','no_date','earlier_than_start','p50_months','p90_months','observed_pct_12m','observed_pct_18m','observed_pct_548d','observed_pct_24m']].round(2).to_string(index=False))
    print('Aggregate results:',OUT/'Z18_aggregate.zip')
if __name__=='__main__':main()
