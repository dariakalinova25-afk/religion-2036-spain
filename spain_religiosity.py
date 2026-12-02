# Spain religiosity, EVS Trend File ZA7503 v3.0.0. Run: python spain_religiosity.py ZA7503_v3-0-0.dta
import sys, pandas as pd, numpy as np, matplotlib
df=pd.read_stata(sys.argv[1],columns=['S002EVS','S003','S009','S020','S017','X002','F024','F028','F050'],convert_categoricals=False)
df[df.S003==724].to_pickle('es.pkl')
es=pd.read_pickle('es.pkl')
waves={1:'1981',2:'1990',3:'1999',4:'2008',5:'2017'}
es['wave']=es.S002EVS.map(waves)
# as in the .do file: negative codes -> missing
for c in ['F024','F028','F050','X002']:
    es.loc[es[c]<0,c]=np.nan
es['god']=es.F050                       # 1=Yes 0=No
es['belong']=es.F024                    # 1=Yes 0=No
es['monthly']=np.where(es.F028.isna(),np.nan,(es.F028<=3).astype(float))  # 1-3 = more than weekly/weekly/monthly
es['cohort']=(es.X002//10*10)
print((es.S017==0).sum(),'zero weights')
def tab(by):
    rows=[]
    for k,g in es.groupby(by):
        r={}
        for v in ['god','belong','monthly']:
            d=g[g[v].notna()]
            r[v+'_w']=100*np.average(d[v],weights=d.S017) if d.S017.sum()>0 else np.nan
            r[v+'_unw']=100*d[v].mean(); r[v+'_n']=len(d)
        rows.append(pd.Series(r,name=k))
    return pd.DataFrame(rows)
tw=tab('wave'); tc=tab('cohort'); twc=tab(['wave','cohort'])
pd.set_option('display.width',250); pd.set_option('display.max_columns',20)
print(tw.round(1)); print(tc.round(1)); print(twc.round(1))
es.to_pickle('es2.pkl'); tw.to_pickle('tw.pkl'); tc.to_pickle('tc.pkl'); twc.to_pickle('twc.pkl')
print(es.cohort.value_counts(dropna=False).sort_index())

matplotlib.use('Agg'); import matplotlib.pyplot as plt
tw=pd.read_pickle('tw.pkl'); tc=pd.read_pickle('tc.pkl'); twc=pd.read_pickle('twc.pkl')
MIN=30
ind=[('god','Believe in God','#257de0'),('belong','Belong to a religion','#f47230'),('monthly','Attend religious services ≥ once a month','#00b894')]
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#999','axes.labelcolor':'#191919','xtick.color':'#666','ytick.color':'#666'})
def style(ax):
    ax.set_ylim(0,100); ax.grid(axis='y',color='#e5e5e5',lw=0.8); ax.set_axisbelow(True); ax.set_ylabel('% of respondents')
# Fig 1
fig,ax=plt.subplots(figsize=(9,5.2))
x=tw.index.astype(str)
for v,l,c in ind:
    y=tw[v+'_w']; ax.plot(x,y,color=c,lw=2,marker='o',ms=7,label=l,markeredgecolor='white',markeredgewidth=1.5)
    for xi,yi in zip(x,y): ax.annotate(f'{yi:.0f}',(xi,yi),textcoords='offset points',xytext=(0,-16 if v=='belong' else 8),ha='center',fontsize=9,color='#191919')
style(ax); ax.set_xlabel('EVS wave (survey year)')
ax.set_title('Spain: religiosity by EVS wave, 1981–2017',loc='left',fontsize=13,color='#191919')
ax.legend(frameon=False,loc='lower left'); fig.text(0.01,0.01,'Data: EVS Trend File 1981–2017 (ZA7503 v3.0.0). Weighted by S017. "Don\'t know" / "No answer" excluded.',fontsize=8,color='#666')
fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig('fig1_spain_by_wave.png',dpi=160)
# Fig 2
fig,ax=plt.subplots(figsize=(9,5.2))
t=tc[tc.god_n>=MIN]; x=[f'{int(c)}s' for c in t.index]
for v,l,c in ind:
    ax.plot(x,t[v+'_w'],color=c,lw=2,marker='o',ms=7,label=l,markeredgecolor='white',markeredgewidth=1.5)
style(ax); ax.set_xlabel('Birth cohort (decade of birth)')
ax.set_title('Spain: religiosity by birth cohort (all waves pooled)',loc='left',fontsize=13,color='#191919')
ax.legend(frameon=False,loc='lower left'); fig.text(0.01,0.01,f'Data: EVS Trend File (ZA7503 v3.0.0), waves 1981–2017 pooled. Weighted by S017. Cohorts with n<{MIN} not shown (1880s, 1890s).',fontsize=8,color='#666')
fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig('fig2_spain_by_cohort.png',dpi=160)
# Fig 3 small multiples: waves as sequential blue ramp
blues=['#b9d6f5','#7fb2ec','#4a8fe0','#2563b8','#123c78']
fig,axs=plt.subplots(1,3,figsize=(15,5.2),sharey=True)
waves=['1981','1990','1999','2008','2017']
for ax,(v,l,_) in zip(axs,ind):
    for w,col in zip(waves,blues):
        d=twc.loc[w]; d=d[d[v+'_n']>=MIN]
        ax.plot(d.index.astype(int),d[v+'_w'],color=col,lw=2,marker='o',ms=6,label=w,markeredgecolor='white',markeredgewidth=1.2)
    style(ax); ax.set_title(l,loc='left',fontsize=12); ax.set_xlabel('Decade of birth'); ax.set_xticks(range(1900,2000,10)); ax.set_xticklabels([f"{y%100:02d}" for y in range(1900,2000,10)])
    if ax is not axs[0]: ax.set_ylabel('')
axs[0].legend(title='Wave',frameon=False,loc='lower left')
fig.suptitle('Spain: birth cohorts in each EVS wave',x=0.01,ha='left',fontsize=13)
fig.text(0.01,0.01,f'Data: EVS Trend File (ZA7503 v3.0.0). Weighted by S017. Cells with n<{MIN} not shown. X axis: 00 = 1900s … 90 = 1990s.',fontsize=8,color='#666')
fig.tight_layout(rect=(0,0.03,1,0.95)); fig.savefig('fig3_spain_cohort_by_wave.png',dpi=160)

tw=pd.read_pickle('tw.pkl'); tc=pd.read_pickle('tc.pkl'); twc=pd.read_pickle('twc.pkl')
ren={'god_w':'Believe in God, % (weighted)','god_n':'N (God)','belong_w':'Belong to a religion, % (weighted)','belong_n':'N (belonging)','monthly_w':'Attend services ≥ once a month, % (weighted)','monthly_n':'N (attendance)',
'god_unw':'Believe in God, % (unweighted)','belong_unw':'Belong to a religion, % (unweighted)','monthly_unw':'Attend services ≥ once a month, % (unweighted)'}
order=list(ren)
def f(t): t=t[order].rename(columns=ren).round(1); return t
tc2=tc.copy(); tc2.index=[f'{int(c)}–{int(c)+9}' for c in tc.index]
twc2=twc.copy(); twc2.index=pd.MultiIndex.from_tuples([(w,f'{int(c)}–{int(c)+9}') for w,c in twc.index],names=['Wave','Birth cohort'])
with pd.ExcelWriter('Spain_religiosity_EVS.xlsx') as xw:
    f(tw).rename_axis('Wave').to_excel(xw,'By wave')
    f(tc2).rename_axis('Birth cohort').to_excel(xw,'By birth cohort')
    f(twc2).to_excel(xw,'Wave x birth cohort')
print('ok')
