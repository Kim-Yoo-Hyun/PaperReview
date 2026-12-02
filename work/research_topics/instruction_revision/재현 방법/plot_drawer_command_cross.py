"""Plot same-command endpoint outcomes without pairing separate policy cohorts."""
import json
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def plot(source,destination):
    r=json.loads(source.read_text());assert r['cross_paths']==256
    fig,axes=plt.subplots(1,2,figsize=(13,5.8))
    metrics=('top30','supported30','bottom30','bottom_supported30')
    labels=('Upper occupancy','Upper support + release','Bottom occupancy','Bottom support + release')
    for ax,kind,title in zip(axes,('closed','open'),('A  Commands collected with bottom closed','B  Commands collected with bottom open')):
        g=r['groups'][kind];n=g['paths'];assert n==128
        for side,shift,color in (('source',-.18,'#274b60'),('target',.18,'#b36b48')):
            values=[g[side]['counts'][m] for m in metrics];yy=np.arange(4)+shift
            scene=kind if side=='source' else ('open' if kind=='closed' else 'closed')
            ax.barh(yy,[100*v/n for v in values],height=.31,color=color,label=f'{side.capitalize()} scene: {scene}')
            for y,v in zip(yy,values):ax.text(100*v/n+1,y,f'{v}/{n}',va='center',fontsize=9)
        ax.set_yticks(np.arange(4),labels);ax.invert_yaxis();ax.set_xlim(0,124)
        ax.set_xticks([0,25,50,75,100]);ax.set_xlabel('Paths (%)');ax.set_title(title,loc='left',fontsize=12,pad=14)
        ax.spines[['top','right','left']].set_visible(False);ax.tick_params(axis='y',length=0)
        ax.legend(frameon=False,loc='upper left',bbox_to_anchor=(0,-.18),fontsize=10)
    fig.suptitle('Fixed-command replay between closed and open drawer scenes',fontsize=17,y=.98)
    fig.text(.5,.035,'Layouts 4 and 5; all 256 stored streams, including failures. Only bottom-slide opening changes within each pair.\n3 s return + 27 s commands; no new policy inference. Source cohorts were collected in separate model runs.',ha='center',va='center',fontsize=10)
    fig.subplots_adjust(left=.16,right=.98,top=.83,bottom=.27,wspace=.75)
    fig.savefig(destination,dpi=150,facecolor='white');plt.close(fig)


if __name__=='__main__':plot(Path(sys.argv[1]),Path(sys.argv[2]))
