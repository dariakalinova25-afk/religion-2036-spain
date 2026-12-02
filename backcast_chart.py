import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
tw=pd.read_pickle('tw.pkl'); r=pd.read_pickle('backcast.pkl').set_index('ind')
ind=[('god','Believe in God','#257de0'),('belong','Belong to a religion','#f47230'),('monthly','Attend religious services ≥ once a month','#00b894')]
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#999','xtick.color':'#666','ytick.color':'#666'})
fig,axs=plt.subplots(1,3,figsize=(15,5.4),sharey=True)
for ax,(v,l,c) in zip(axs,ind):
    x=r.loc[v]
    ax.axvspan(1978,2008,color='#f3f3f3',lw=0); ax.text(1980,96,'data the system was "trained" on',fontsize=8.5,color='#666')
    ax.plot([1981,1990,1999,2008],tw[v+'_w'].values[:4],color=c,lw=2,marker='o',ms=7,markeredgecolor='white',markeredgewidth=1.5,label='EVS data 1981–2008')
    ax.fill_between([2008,2017],[tw.loc['2008',v+'_w'],x.blo],[tw.loc['2008',v+'_w'],x.bhi],color=c,alpha=0.12,lw=0,label='Wider forecast range')
    ax.fill_between([2008,2017],[tw.loc['2008',v+'_w'],x.lo],[tw.loc['2008',v+'_w'],x.hi],color=c,alpha=0.35,lw=0,label='Main forecast range')
    ax.plot([2017],[x.act],marker='D',ms=10,color='#191919',markeredgecolor='white',markeredgewidth=1.5,ls='none',label='Actual 2017')
    ax.annotate(f'actual {x.act:.0f}',(2017,x.act),xytext=(8,0),textcoords='offset points',va='center',fontsize=10,color='#191919')
    verdict='within range' if x.in_main else ('only within wider range' if x.in_wide else 'outside range')
    ax.set_title(f'{l}\nforecast {x.lo:.0f}–{x.hi:.0f} → {verdict}',loc='left',fontsize=11.5)
    ax.set_ylim(0,100); ax.set_xlim(1978,2024); ax.grid(axis='y',color='#e5e5e5'); ax.set_axisbelow(True)
    ax.set_xticks([1981,1990,1999,2008,2017])
axs[0].set_ylabel('% of adults (18+)'); axs[0].legend(frameon=False,loc='lower left',fontsize=9)
fig.suptitle('Self-test: forecasting 2017 from 1981–2008 data only (Spain)',x=0.01,ha='left',fontsize=13)
fig.text(0.01,0.01,'Data: EVS Trend File (ZA7503 v3.0.0), weighted by S017. Same system as the 2036 forecast; 4 scenarios + 500 bootstrap replications.',fontsize=8,color='#666')
fig.tight_layout(rect=(0,0.03,1,0.95)); fig.savefig('fig5_backcast_2017.png',dpi=160)
names={'god':'Believe in God','belong':'Belong to a religion','monthly':'Attend services ≥ once a month'}
t=pd.DataFrame({'Indicator':[names[i] for i in r.index],'Forecast 2017, main range, %':[f'{a:.1f}–{b:.1f}' for a,b in zip(r.lo,r.hi)],
 'Forecast 2017, wider range, %':[f'{a:.1f}–{b:.1f}' for a,b in zip(r.blo,r.bhi)],'Actual 2017, %':r.act.round(1).values,
 'Within main range':np.where(r.in_main,'yes','no'),'Within wider range':np.where(r.in_wide,'yes','no')})
t.to_csv('backcast_2017.csv',index=False); print(t.to_string())
