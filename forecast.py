import pandas as pd, numpy as np
es0=pd.read_pickle('es2.pkl'); es0=es0[es0.cohort.notna()].copy()
es0['year']=es0.S020.astype(int); es0['age']=es0.year-es0.X002
IND=['god','belong','monthly']; MIN=30
def cells(es,v):
    d=es[es[v].notna()]
    g=d.assign(wv=d[v]*d.S017).groupby(['cohort','year']).agg(wv=('wv','sum'),w=('S017','sum'),n=(v,'size')).reset_index()
    g['p']=100*g.wv/g.w; return g[g.n>=MIN]
def slope(c):
    c=c.groupby('cohort').filter(lambda g: len(g)>=2)
    num=den=0
    for _,g in c.groupby('cohort'):
        ym=np.average(g.year,weights=g.n); pm=np.average(g.p,weights=g.n)
        num+=np.sum(g.n*(g.year-ym)*(g.p-pm)); den+=np.sum(g.n*(g.year-ym)**2)
    return num/den
def forecast(es,v,base,target,recent_from,new_cohorts,trend_cohorts):
    c=cells(es[es.year<=base],v)
    b={'all':slope(c),'recent':slope(c[c.year>=recent_from])}
    last=c[c.year==base].set_index('cohort').p
    t=last.loc[trend_cohorts]; k,a=np.polyfit(t.index,t.values,1)
    newv={'flat':{nc:last.loc[trend_cohorts[-1]] for nc in new_cohorts},
          'linear':{nc:a+k*nc for nc in new_cohorts}}
    # age structure of the base-year sample, moved to target year
    s=es[es.year==base]; aw=s.groupby('age').S017.sum(); aw=aw/aw.sum()
    coh=((target-aw.index)//10*10)
    out={}
    for bk,bv in b.items():
        for nk,nv in newv.items():
            lev=pd.concat([last.drop(new_cohorts,errors='ignore'),pd.Series(nv)])
            lev=(lev+bv*(target-base)).clip(0,100)  # each cohort kept within 0-100%
            vals=np.array([lev.get(cc,np.nan) for cc in coh])
            m=~np.isnan(vals)
            out[(bk,nk)]=float(np.clip(np.sum(vals[m]*aw.values[m])/aw.values[m].sum(),0,100))
    return out,b,newv
def run(es,**kw):
    return {v:forecast(es,v,**kw) for v in IND}
F=dict(base=2017,target=2036,recent_from=2008,new_cohorts=[2000,2010],trend_cohorts=[1950,1960,1970,1980,1990])
B=dict(base=2008,target=2017,recent_from=1999,new_cohorts=[1990],trend_cohorts=[1940,1950,1960,1970,1980])
rng=np.random.default_rng(2036); R=500
groups=[g.index.values for _,g in es0.groupby('year')]
def boot(kw):
    res={v:[] for v in IND}
    for r in range(R):
        idx=np.concatenate([rng.choice(ix,len(ix),replace=True) for ix in groups])
        es=es0.loc[idx]
        o=run(es,**kw)
        for v in IND: res[v].append(o[v][0])
    return res
point=run(es0,**F); bt=boot(F)
pointB=run(es0,**B); btB=boot(B)
import pickle; pickle.dump(dict(point=point,bt=bt,pointB=pointB,btB=btB),open('forecast.pkl','wb'))
for name,p,b in [('2036',point,bt),('BACKTEST 2017',pointB,btB)]:
    print('\n==',name)
    for v in IND:
        sc,bb,nv=p[v]; df=pd.DataFrame(b[v])
        lo=min(df[c].quantile(.025) for c in df); hi=max(df[c].quantile(.975) for c in df)
        print(v,{f'{k[0]}/{k[1]}':round(x,1) for k,x in sc.items()},'| scen range %.1f–%.1f | with sampling %.1f–%.1f'%(min(sc.values()),max(sc.values()),lo,hi),'| b',{k:round(x,3) for k,x in bb.items()},'| new',{k:{kk:round(vv,1) for kk,vv in d.items()} for k,d in nv.items()})
