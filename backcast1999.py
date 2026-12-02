# Back-cast 2: train on 1981-1999 only, "predict" 2008 and 2017
exec(open('forecast.py').read().split("F=dict(")[0])
import pickle
tw=pd.read_pickle('tw.pkl')
common=dict(base=1999,recent_from=1990,new_cohorts=[1980,1990],trend_cohorts=[1930,1940,1950,1960,1970])
specs={2008:dict(target=2008,**common),2017:dict(target=2017,**common)}
rng=np.random.default_rng(1999); R=500
groups=[g.index.values for _,g in es0.groupby('year')]
res={}
for t,kw in specs.items():
    point=run(es0,**kw); bt={v:[] for v in IND}
    for r in range(R):
        idx=np.concatenate([rng.choice(ix,len(ix),replace=True) for ix in groups])
        o=run(es0.loc[idx],**kw)
        for v in IND: bt[v].append(o[v][0])
    res[t]=(point,bt)
pickle.dump(res,open('backcast1999.pkl','wb'))
names={'god':'Believe in God','belong':'Belong to a religion','monthly':'Attend services ≥ once a month'}
rows=[]
for t,(point,bt) in res.items():
    for v in IND:
        sc,b,nv=point[v]; d=pd.DataFrame(bt[v])
        lo,hi=min(sc.values()),max(sc.values()); blo=min(d[k].quantile(.025) for k in d); bhi=max(d[k].quantile(.975) for k in d)
        act=tw.loc[str(t),v+'_w']
        rows.append({'Wave':t,'Indicator':names[v],'Forecast, main range, %':f'{lo:.1f}–{hi:.1f}','Forecast, wider range, %':f'{blo:.1f}–{bhi:.1f}','Actual, %':round(act,1),
          'Deviation from nearest bound, pp':round(0 if lo<=act<=hi else (act-hi if act>hi else act-lo),1),
          'Within main range':'yes' if lo<=act<=hi else 'no','Within wider range':'yes' if blo<=act<=bhi else 'no','_lo':lo,'_hi':hi,'_blo':blo,'_bhi':bhi,'_v':v})
        if t==2008: print(v,'b',{k:round(x,3) for k,x in b.items()},'new',{k:{kk:round(vv,1) for kk,vv in dd.items()} for k,dd in nv.items()})
T=pd.DataFrame(rows); T.to_pickle('backcast1999_table.pkl')
T[[c for c in T if not c.startswith('_')]].to_csv('backcast_1999_to_2008_2017.csv',index=False)
print(T[[c for c in T if not c.startswith('_')]].to_string())
