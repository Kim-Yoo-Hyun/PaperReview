"""Plot original/prepared capability rates with their actual denominators."""
import json
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def plot(source,destination):
    r=json.loads(source.read_text());g=r['groups'];assert r['paths']==160
    fig,axes=plt.subplots(1,2,figsize=(14,6.3),gridspec_kw={'width_ratios':[1,1.35]})
    metrics=['top15','top30','supported30'];labels=['15 s occupancy','30 s occupancy','30 s support + release']
    for group,shift,color,label in [('original',-.18,'#274b60','Original scene'),('prepared',.18,'#4d8979','Prepared, drawers closed')]:
        n=g[group]['paths'];values=[g[group]['counts'][m] for m in metrics]
        yy=np.arange(3)+shift
        axes[0].barh(yy,[100*v/n for v in values],height=.31,color=color,label=label)
        for y,v in zip(yy,values):axes[0].text(100*v/n+1,y,f'{v}/{n}',va='center',fontsize=10)
    axes[0].set_yticks(np.arange(3),labels);axes[0].invert_yaxis()
    axes[0].set_title('A  Placement with two native camera inputs',loc='left',pad=14)
    axes[0].legend(frameon=False,loc='upper left',bbox_to_anchor=(-.01,-.16))
    strata=[(l,b) for l in (4,5) for b in (1,2)]
    for group,shift,color,label in [('original',-.24,'#274b60','Original'),('native',0,'#4d8979','Prepared: native tool'),('crossed',.24,'#cfaa58','Prepared: moved tool')]:
        values=[g[f'{l}/b{b}/{group}'] for l,b in strata];yy=np.arange(4)+shift
        rates=[100*v['counts']['supported30']/v['paths'] for v in values]
        axes[1].barh(yy,rates,height=.21,color=color,label=label)
        for y,rate,v in zip(yy,rates,values):axes[1].text(rate+1,y,f"{v['counts']['supported30']}/{v['paths']}",va='center',fontsize=9)
    axes[1].set_yticks(np.arange(4),[f'Layout {l} · Load {b}' for l,b in strata]);axes[1].invert_yaxis()
    axes[1].axvline(75,color='#777777',linestyle='--',linewidth=1,zorder=0)
    axes[1].set_title('B  30 s support + release by layout and load',loc='left',pad=14)
    axes[1].legend(frameon=False,loc='upper left',bbox_to_anchor=(-.01,-.16),ncol=2,fontsize=10)
    for ax in axes:
        ax.set_xlim(0,119);ax.set_xticks([0,25,50,75,100]);ax.set_xlabel('Success rate (%)')
        ax.spines[['top','right','left']].set_visible(False);ax.tick_params(axis='y',length=0)
    fig.suptitle('Basic upper-drawer placement on official layouts 4 and 5',fontsize=18,y=.98)
    fig.text(.5,.91,'Original objects/posture versus matched prepared objects/postures with non-target drawers closed.',ha='center',fontsize=10)
    fig.text(.5,.045,'8 fixed seeds, two fresh loads of one checkpoint. 3 s preparation + 27 s policy; no image swaps.\nProspective screen: ≥75% in every stratum and ≤12.5 percentage-point loss after preparation; not an equivalence test.',ha='center',va='center',fontsize=10)
    fig.subplots_adjust(left=.16,right=.98,top=.81,bottom=.27,wspace=.65)
    fig.savefig(destination,dpi=150,facecolor='white');plt.close(fig)


if __name__=='__main__':plot(Path(sys.argv[1]),Path(sys.argv[2]))
