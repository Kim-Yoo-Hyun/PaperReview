"""Plot matched targets at the two-frame dose and the state reached before the second query."""
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

ROUTES = ('early','late','external_wrist','wrist_external')
LABELS = ['Both at 0.50 s', 'Both at 0.75 s', 'External → wrist', 'Wrist → external']


def plot(report, output):
    data = json.loads(report.read_bytes())['groups']['all']
    targets = data['primary']['reference_targets']
    actual = [k for k in targets if k not in ('all','none')]
    rows = [[sum(targets[k]['routes'][v]['both'] for k in actual) for v in ROUTES],
            [targets.get('none',{}).get('routes',{}).get(v,{}).get('both',0) for v in ROUTES]]
    denominators = [sum(targets[k]['n'] for k in actual), targets.get('none',{}).get('n',0)]
    fig, (a,b) = plt.subplots(1,2,figsize=(11,4.3), gridspec_kw={'width_ratios':[1.07,1]})
    fig.subplots_adjust(left=.14,right=.96,wspace=.63,bottom=.23,top=.75)
    fig.suptitle('One simultaneous observation or two staggered views?',fontsize=16,y=.97)
    fig.text(.5,.87,'Each schedule replaces two frames. The ≈160 mm drawer is shown as 76 mm. The reference changes both views twice.',
             ha='center',fontsize=10)
    y = np.arange(4)
    for column,(totals,n) in enumerate(zip(rows,denominators,strict=True)):
        for row,num in enumerate(totals):
            a.add_patch(Rectangle((column-.48,row-.35),.96,.70,facecolor='#d1e8e6' if num else '#eff2f4',edgecolor='none'))
            a.text(column,row,f'{num} / {n}' if n else '—',va='center',ha='center',fontsize=10,
                   color='#135c63' if num else '#44505b',fontweight='bold' if num else 'normal')
    label = 'Bottom drawer' if actual == ['bottom'] else 'Contact target'
    a.set(xticks=[0,1],xticklabels=[label,'No contact'],xlim=(-.52,1.52))
    a.set_xlabel('Exact matches / starts with this reference outcome',fontsize=9)
    a.set_title('First contact, when the reference changed it',fontsize=11)
    a.tick_params(axis='x',length=0)
    a.spines['bottom'].set_visible(False)
    stats = [data['q2_actions_and_q3_pose']['self/'+v]['q3_xyz_mm'] for v in ROUTES]
    for i,s in enumerate(stats):
        b.plot([s['min'],s['max']],[i,i],color='#9dabb7',linewidth=3,solid_capstyle='round')
        b.scatter([s['median']],[i],color='#263e59',s=36,zorder=3)
        b.annotate(f"{s['median']:.1f}",(s['max'],i),xytext=(8,0),textcoords='offset points',va='center',fontsize=8)
    span = max(1,max(s['max'] for s in stats))
    b.set(xlabel='Distance from the unchanged-width path (mm)',xlim=(-.04*span,1.16*span))
    b.set_title('Gripper position at 0.75 s, all starts',fontsize=11)
    b.text(.5,-.29,'Point and label = median    Line = min–max',transform=b.transAxes,ha='center',fontsize=8)
    for ax in (a,b):
        ax.set(yticks=y,yticklabels=LABELS,ylim=(3.6,-.6))
        ax.spines[['left','right','top']].set_visible(False)
        ax.tick_params(axis='y',length=0)
    fig.savefig(output,dpi=170,bbox_inches='tight',facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    plot(Path(sys.argv[1]),Path(sys.argv[2]))
