"""Plot early-camera outcomes and paired occupancy relative to both early views."""
import json
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def plot(source,destination):
    g=json.loads(source.read_text())['groups']['all'];n=g['sextets']
    views=['self','prefix_self','prefix_external','prefix_wrist','prefix_both','both']
    labels=['Actual width throughout','No early swaps','External early','Wrist early','Both early','Both views, first 1 s']
    fig,(left,right)=plt.subplots(1,2,figsize=(14.4,6.4),gridspec_kw=dict(width_ratios=[1.25,1]))
    for metric,offset,color,label in [('top15',-.23,'#a2b7c4','15 s occupancy'),('top30',0,'#274b60','30 s occupancy'),('supported30',.23,'#4d8979','30 s support + release')]:
        values=[g['upper'][v][metric] for v in views];ys=np.arange(len(views))+offset
        left.barh(ys,values,height=.2,color=color,label=label)
        for y,value in zip(ys,values):left.text(value+n*.012,y,str(value),va='center',fontsize=10)
    left.set_yticks(np.arange(len(views)),labels);left.invert_yaxis();left.set_xlim(0,n*1.10)
    left.set_xlabel(f'Trajectories / {n} per schedule');left.set_title('Upper-drawer outcomes',pad=13)
    left.spines[['top','right','left']].set_visible(False);left.tick_params(axis='y',length=0)
    subset=['prefix_self','prefix_external','prefix_wrist'];base=np.zeros(3)
    for key,color,label in [('retained','#4d8979','Retained'),('lost','#b45d5d','Lost'),('gained','#cfaa58','Gained'),('neither','#e2e5e7','Neither')]:
        values=np.array([g['paired_to_reference'][v]['top30'][key] for v in subset])
        right.barh(np.arange(3),values,left=base,color=color,height=.45,label=label)
        for i,value in enumerate(values):
            if value>=max(2,n*.03):right.text(base[i]+value/2,i,str(value),ha='center',va='center',fontsize=11)
        base+=values
    right.set_yticks(np.arange(3),['No early swaps','External early','Wrist early']);right.invert_yaxis();right.set_xlim(0,n)
    right.set_xlabel(f'Matched starts / {n}');right.set_title('30 s occupancy pairs vs Both early',pad=13)
    right.spines[['top','right','left']].set_visible(False);right.tick_params(axis='y',length=0)
    left.legend(loc='upper left',bbox_to_anchor=(-.01,-.16),ncol=1,frameon=False,fontsize=10)
    right.legend(loc='upper left',bbox_to_anchor=(-.01,-.16),ncol=2,frameon=False,fontsize=10)
    fig.suptitle('Which early camera cues preserve upper placement?',fontsize=19,y=.98)
    fig.text(.5,.91,'Early: 0.00 / 0.25 s. The four prefix conditions swap only the external view at 0.50 / 0.75 s. Both inputs remain present.',ha='center',fontsize=10.5)
    footer=('Two layouts · four return postures · two gripper starts · eight seeds · two fresh model loads'
            if n==128 else f'Partial collection check: {n} sextets; not the final cohort')
    fig.text(.5,.045,footer+'\nSwaps occur only in the first 1 s; endpoint times include 3 s arm return.',ha='center',va='center',fontsize=10)
    fig.subplots_adjust(left=.16,right=.97,top=.80,bottom=.28,wspace=.68)
    fig.savefig(destination,dpi=150,facecolor='white');plt.close(fig)


if __name__=='__main__':plot(Path(sys.argv[1]),Path(sys.argv[2]))
