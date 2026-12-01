"""Plot held-out outcomes, paired losses and layout-by-model transfer checks."""
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def plot(source,destination):
    result=json.loads(source.read_text())
    groups=result['groups'];g=groups['all'];n=g['quintets']
    assert n == 128 and result['paths'] == 640
    views=['self','wrist_none','wrist_early','wrist_late','both']
    labels=['Actual width','No wrist cue','Early wrist only','Late wrist only','Early + late wrist']
    fig,axes=plt.subplots(1,3,figsize=(19,6.2),gridspec_kw={'width_ratios':[1.1,1,1]})
    for metric,shift,color,label in [('top30',-.17,'#274b60','30 s occupancy'),
                                     ('supported30',.17,'#4d8979','30 s support + release')]:
        vals=[g['upper'][v][metric] for v in views]
        ys=np.arange(5)+shift
        axes[0].barh(ys,vals,height=.3,color=color,label=label)
        for y,v in zip(ys,vals):axes[0].text(v+1.3,y,str(v),va='center',fontsize=10)
    axes[0].set_yticks(np.arange(5),labels)
    axes[0].set_xlim(0,n*1.1);axes[0].invert_yaxis()
    axes[0].set_xlabel(f'Trajectories / {n} per schedule')
    axes[0].set_title('A  Outcomes in unused layouts',loc='left',pad=15)
    axes[0].legend(frameon=False,loc='upper left',bbox_to_anchor=(-.01,-.17))
    metrics=['top30','supported30'];base=np.zeros(2)
    for key,color,label in [('retained','#4d8979','Retained'),('lost','#b45d5d','Lost'),
                             ('gained','#cfaa58','Gained'),('neither','#e2e5e7','Neither')]:
        vals=np.array([g['paired_to_full']['wrist_late'][m][key] for m in metrics])
        axes[1].barh(np.arange(2),vals,left=base,height=.4,color=color,label=label)
        for i,v in enumerate(vals):
            if v>=3:axes[1].text(base[i]+v/2,i,str(v),ha='center',va='center',fontsize=10)
        base+=vals
    axes[1].set_yticks([0,1],['Occupancy','Support + release']);axes[1].invert_yaxis()
    axes[1].set_xlim(0,n);axes[1].set_xlabel(f'Paired starts / {n}')
    axes[1].set_title('B  Full wrist cues → Late only',loc='left',pad=15)
    axes[1].legend(frameon=False,ncol=2,loc='upper left',bbox_to_anchor=(-.01,-.17))
    strata=[(l,b) for l in (4,5) for b in (1,2)]
    for view,shift,color,label in [('self',-.17,'#a2b7c4','Actual width'),('wrist_late',.17,'#4d8979','Late wrist only')]:
        vals=[groups[f'layout_{l}/model_{b}']['upper'][view]['supported30'] for l,b in strata]
        ys=np.arange(4)+shift
        axes[2].barh(ys,vals,height=.3,color=color,label=label)
        for y,v in zip(ys,vals):axes[2].text(v+.4,y,str(v),va='center',fontsize=10)
    axes[2].set_yticks(np.arange(4),[f'Layout {l} · Load {b}' for l,b in strata])
    axes[2].invert_yaxis();axes[2].set_xlim(0,35)
    axes[2].set_xlabel('30 s support + release / 32')
    axes[2].set_title('C  Transfer against actual width',loc='left',pad=15)
    axes[2].legend(frameon=False,loc='upper left',bbox_to_anchor=(-.01,-.17))
    for ax in axes:
        ax.spines[['top','right','left']].set_visible(False);ax.tick_params(axis='y',length=0)
    fig.suptitle('Frozen wrist timing on official initial layouts 4 and 5',fontsize=19,y=.98)
    fig.text(.5,.91,'Two return postures and two gripper positions per layout; physics-qualified bowl/plate shifts.',ha='center',fontsize=11)
    fig.text(.5,.045,'64 state/seed combinations, each repeated in two fresh model loads. Both cameras remain present.\nExternal narrow cue: first 1 s; late wrist cue: 0.50 / 0.75 s. Endpoint times include 3 s arm return.',ha='center',va='center',fontsize=10)
    fig.subplots_adjust(left=.10,right=.98,top=.80,bottom=.27,wspace=.7)
    fig.savefig(destination,dpi=150,facecolor='white');plt.close(fig)


if __name__=='__main__':
    plot(Path(sys.argv[1]),Path(sys.argv[2]))
