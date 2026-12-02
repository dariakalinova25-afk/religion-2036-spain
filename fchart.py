import pandas as pd, numpy as np, pickle, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
tw=pd.read_pickle('tw.pkl'); F=pickle.load(open('forecast.pkl','rb'))
ind=[('god','Believe in God','#257de0'),('belong','Belong to a religion','#f47230'),('monthly','Attend religious services ≥ once a month','#00b894')]
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#999','xtick.color':'#666','ytick.color':'#666'})
fig,axs=plt.subplots(1,3,figsize=(15,5.4),sharey=True)
yrs=[1981,1990,1999,2008,2017]; rows=[]
for ax,(v,l,c) in zip(axs,ind):
    sc=F['point'][v][0]; bt=pd.DataFrame(F['bt'][v])
    lo,hi=min(sc.values()),max(sc.values())
    blo=min(bt[k].quantile(.025) for k in bt); bhi=max(bt[k].quantile(.975) for k in bt)
    rows.append([l,round(lo,1),round(hi,1),round(blo,1),round(bhi,1)])
    y17=tw.loc['2017',v+'_w']
    ax.fill_between([2017,2036],[y17,blo],[y17,bhi],color=c,alpha=0.12,lw=0,label='Wider range (incl. sampling error)')
    ax.fill_between([2017,2036],[y17,lo],[y17,hi],color=c,alpha=0.35,lw=0,label='Main range (4 scenarios)')
    ax.plot(yrs,tw[v+'_w'].values,color=c,lw=2,marker='o',ms=7,markeredgecolor='white',markeredgewidth=1.5,label='EVS data')
    for yy,txt,off in [(hi,f'{hi:.0f}',4),(lo,f'{lo:.0f}',-12)]:
        ax.annotate(txt,(2036,yy),xytext=(6,off),textcoords='offset points',fontsize=10,color='#191919',va='center')
    ax.annotate(f'{blo:.0f}–{bhi:.0f}',(2036,bhi),xytext=(6,12),textcoords='offset points',fontsize=8.5,color='#666')
    ax.set_ylim(0,100); ax.set_xlim(1978,2041); ax.grid(axis='y',color='#e5e5e5'); ax.set_axisbelow(True)
    ax.set_xticks([1981,1990,1999,2008,2017,2036]); ax.set_title(l,loc='left',fontsize=12)
axs[0].set_ylabel('% of adults (18+)'); axs[0].legend(frameon=False,loc='lower left',fontsize=9)
fig.suptitle('Spain: religiosity forecast to 2036',x=0.01,ha='left',fontsize=13)
fig.text(0.01,0.01,'Data: EVS Trend File 1981–2017 (ZA7503 v3.0.0), weighted by S017. Forecast: cohort replacement + within-cohort change; 500 bootstrap replications.',fontsize=8,color='#666')
fig.tight_layout(rect=(0,0.03,1,0.95)); fig.savefig('fig4_spain_forecast_2036.png',dpi=160)
pd.DataFrame(rows,columns=['Indicator','Min (scenarios)','Max (scenarios)','Min (incl. sampling error)','Max (incl. sampling error)']).to_csv('forecast_2036.csv',index=False)
print(rows)
