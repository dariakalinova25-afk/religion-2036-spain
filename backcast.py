import pandas as pd, numpy as np, pickle
F=pickle.load(open('forecast.pkl','rb')); tw=pd.read_pickle('tw.pkl'); twc=pd.read_pickle('twc.pkl')
IND=['god','belong','monthly']; rows=[]
for v in IND:
    sc,b,nv=F['pointB'][v]; bt=pd.DataFrame(F['btB'][v])
    lo,hi=min(sc.values()),max(sc.values())
    blo=min(bt[k].quantile(.025) for k in bt); bhi=max(bt[k].quantile(.975) for k in bt)
    act=tw.loc['2017',v+'_w']
    rows.append(dict(ind=v,lo=lo,hi=hi,blo=blo,bhi=bhi,act=act,
      in_main=lo<=act<=hi,in_wide=blo<=act<=bhi,
      b_all=b['all'],b_recent=b['recent'],new_flat=nv['flat'][1990],new_lin=nv['linear'][1990]))
    # diagnostics: actual within-cohort change 2008->2017 per cohort (pp/yr)
    d=pd.DataFrame({'p08':twc.loc['2008'][v+'_w'],'n08':twc.loc['2008'][v+'_n'],'p17':twc.loc['2017'][v+'_w'],'n17':twc.loc['2017'][v+'_n']}).dropna()
    d=d[(d.n08>=30)&(d.n17>=30)]
    d['ch_per_yr']=(d.p17-d.p08)/9
    w=np.minimum(d.n08,d.n17)
    print(v,'actual within-cohort pp/yr 2008-17: %.3f'%np.average(d.ch_per_yr,weights=w), d.ch_per_yr.round(2).to_dict())
    print('   1990s cohort actual 2017: %.1f'%twc.loc[('2017',1990.0),v+'_w'])
r=pd.DataFrame(rows); print(r.round(2).to_string())
r.to_pickle('backcast.pkl')
