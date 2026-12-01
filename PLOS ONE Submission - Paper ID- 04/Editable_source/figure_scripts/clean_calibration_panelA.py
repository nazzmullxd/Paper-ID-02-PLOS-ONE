from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path('/mnt/data/plos_submission_revised/figures_source')
import numpy as np
opo=['OPO1','OPO2','OPO3','OPO4','OPO5','OPO6']
y=np.array([.0795,.0524,.0473,.0673,.0958,.0524])
r=np.array([.0997,.0385,.0690,.0097,.0620,.0676])
a=np.array([.0963,.0377,.0739,.0084,.0564,.0696])
fig,ax=plt.subplots(figsize=(5.2,4.1),dpi=300)
fig.subplots_adjust(left=.17,right=.96,top=.95,bottom=.16)
ax.plot([0,.108],[0,.108],color='#478DB4',ls='--',lw=1.2,alpha=.85)
ax.scatter(r,y,s=48,color='#1f77b4',label='S+C+M',zorder=4)
ax.scatter(a,y,s=42,color='#ff7f0e',marker='s',label='S+C+M+O*',zorder=5)
# Offsets are relative to the pair center and optimized to avoid overlap.
xyoffs=[(-37,10),(-26,-14),(15,-23),(17,-8),(18,-12),(15,13)]
for name,yp,rp,ap,delta in zip(opo,y,r,a,xyoffs):
 x=(rp+ap)/2
 ax.annotate(name,(x,yp),xytext=delta,textcoords='offset points',fontsize=9,weight='normal',
             color='#1D3040',arrowprops=dict(arrowstyle='-',color='#B5B5B5',lw=.55,shrinkA=1,shrinkB=6))
ax.set_xlabel('Mean predicted probability',fontsize=10)
ax.set_ylabel('Observed prevalence',fontsize=10)
ax.set_xlim(0,.112);ax.set_ylim(0,.111)
ax.tick_params(axis='both',labelsize=9)
ax.legend(loc='upper left',fontsize=8,frameon=True)
fig.savefig(p/'Fig3a_readable.pdf',bbox_inches='tight',pad_inches=.12)
plt.close(fig)
print('updated source',p/'Fig3a_readable.pdf')
