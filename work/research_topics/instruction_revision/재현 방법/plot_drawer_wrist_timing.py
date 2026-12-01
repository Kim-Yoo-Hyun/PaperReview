"""Plot wrist-cue timing outcomes and matched retention of full-camera placement."""
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def plot(source, destination):
    g = json.loads(source.read_text())['groups']['all']
    n = g['quintets']
    views = ['self', 'wrist_none', 'wrist_early', 'wrist_late', 'both']
    labels = ['Actual width', 'No wrist cue', 'Early wrist only', 'Late wrist only', 'Early + late wrist']
    fig, (left, right) = plt.subplots(1, 2, figsize=(14, 6.2))
    for metric, offset, color, label in [
            ('top15', -.23, '#a2b7c4', '15 s occupancy'),
            ('top30', 0, '#274b60', '30 s occupancy'),
            ('supported30', .23, '#4d8979', '30 s support + release')]:
        values = [g['upper'][v][metric] for v in views]
        ys = np.arange(len(views)) + offset
        left.barh(ys, values, height=.2, color=color, label=label)
        for y, value in zip(ys, values):
            left.text(value + n*.012, y, str(value), va='center', fontsize=10)
    left.set_yticks(np.arange(len(views)), labels)
    left.invert_yaxis()
    left.set_xlim(0, n*1.10)
    left.set_xlabel(f'Trajectories / {n} per schedule')
    left.set_title('Upper-drawer outcomes', pad=13)
    subset = ['wrist_none', 'wrist_early', 'wrist_late']
    base = np.zeros(3)
    for key, color, label in [('retained', '#4d8979', 'Retained'), ('lost', '#b45d5d', 'Lost'),
                              ('gained', '#cfaa58', 'Gained'), ('neither', '#e2e5e7', 'Neither')]:
        values = np.array([g['paired_to_full'][v]['top30'][key] for v in subset])
        right.barh(np.arange(3), values, left=base, color=color, height=.45, label=label)
        for i, value in enumerate(values):
            if value >= 2:
                right.text(base[i]+value/2, i, str(value), ha='center', va='center', fontsize=11)
        base += values
    right.set_yticks(np.arange(3), labels[1:4])
    right.invert_yaxis()
    right.set_xlim(0, n)
    right.set_xlabel(f'Matched starts / {n}')
    right.set_title('30 s occupancy pairs vs Early + late wrist', pad=13)
    for ax in (left, right):
        ax.spines[['top', 'right', 'left']].set_visible(False)
        ax.tick_params(axis='y', length=0)
    left.legend(loc='upper left', bbox_to_anchor=(-.01, -.16), frameon=False, fontsize=10)
    right.legend(loc='upper left', bbox_to_anchor=(-.01, -.16), ncol=2, frameon=False, fontsize=10)
    fig.suptitle('When does the wrist-view width cue help placement?', fontsize=19, y=.98)
    fig.text(.5, .91, 'External cue: first 1 s in all four wrist schedules. Early: 0.00 / 0.25 s; late: 0.50 / 0.75 s.', ha='center', fontsize=11)
    footer = ('64 initial-state/seed combinations, each repeated in two fresh model loads'
              if n == 128 else f'Partial check: {n} quintets; not the final cohort')
    fig.text(.5, .045, footer+'\nBoth camera inputs remain present. Endpoint times include 3 s arm return.', ha='center', va='center', fontsize=10)
    fig.subplots_adjust(left=.13, right=.98, top=.80, bottom=.28, wspace=.65)
    fig.savefig(destination, dpi=150, facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    plot(Path(sys.argv[1]), Path(sys.argv[2]))
