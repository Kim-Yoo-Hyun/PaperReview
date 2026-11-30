"""Plot observed upper-drawer occupancy and paired changes across later camera schedules."""
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def plot(source, destination):
    result = json.loads(source.read_text())
    all_cases = result['groups']['all']
    views = ['self', 'early', 'late', 'external_wrist', 'wrist_external', 'both']
    labels = ['No later swaps', 'Both at 0.50 s', 'Both at 0.75 s',
              'External → wrist', 'Wrist → external', 'Both at both times']
    rows = np.arange(len(views))
    fig, (left, right) = plt.subplots(1, 2, figsize=(14.4, 5.8), gridspec_kw=dict(width_ratios=[1.3, 1]))
    series = [('top15', -.23, '#a2b7c4', '15 s occupancy'), ('top30', 0, '#274b60', '30 s occupancy'),
              ('supported30', .23, '#4d8979', '30 s support + release')]
    for key, delta, color, label in series:
        values = [all_cases['upper'][v][key] for v in views]
        left.barh(rows + delta, values, height=.20, color=color, label=label)
        for y, value in zip(rows + delta, values):
            left.text(value + 1.1, y, str(value), va='center', fontsize=10)
    left.set_yticks(rows, labels)
    left.set_xlim(0, 140)
    left.set_xlabel('Trajectories / 128 per schedule')
    left.set_title('Upper occupancy', pad=13)
    left.legend(frameon=False, loc='lower right', fontsize=9)
    candidates = views[1:-1]
    bars = all_cases['paired_to_full']
    lost = [-bars[v]['top30']['lost'] for v in candidates]
    gained = [bars[v]['top30']['gained'] for v in candidates]
    right.barh(np.arange(4), lost, color='#c67b66', label='Lost')
    right.barh(np.arange(4), gained, color='#4d8979', label='Gained')
    for y, (loss, gain) in enumerate(zip(lost, gained)):
        right.text(loss + 2.5, y, str(-loss), ha='left', va='center', color='white')
        right.text(gain + .7, y, str(gain), ha='left', va='center')
    extent = max(5, max(-min(lost), max(gained)) + 7)
    right.set_xlim(-extent, extent)
    right.axvline(0, color='#89939a', lw=.8)
    right.set_yticks(np.arange(4), labels[1:-1])
    right.set_xlabel('Paired change in 30 s occupancy vs. four late swaps')
    right.set_title('Two fewer late narrow-view swaps', pad=13)
    right.legend(frameon=False, loc='lower right')
    for axis in (left, right):
        axis.invert_yaxis()
        axis.spines[['top', 'right', 'left']].set_visible(False)
        axis.tick_params(axis='y', length=0)
    fig.suptitle('Can two later narrow-view swaps retain upper-drawer occupancy?', fontsize=19, y=.98)
    fig.text(.5, .90, 'Both cameras show 76 mm at 0.00 and 0.25 s. Every query retains both camera inputs; the real drawer starts ≈160 mm open.',
             ha='center', fontsize=11)
    fig.text(.5, .025, 'Two layouts · four return postures · two gripper starts · eight seeds · two fresh model loads',
             ha='center', fontsize=10)
    fig.subplots_adjust(left=.17, right=.97, top=.79, bottom=.14, wspace=.67)
    fig.savefig(destination, dpi=150, facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    plot(Path(sys.argv[1]), Path(sys.argv[2]))
