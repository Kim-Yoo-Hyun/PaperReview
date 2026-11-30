"""Plot placement and the two-by-two choice of camera at the later queries."""
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def plot(source, destination):
    result = json.loads(source.read_text())['groups']['all']
    total = result['sextets']
    views = ['self', 'external', 'wrist', 'external_wrist', 'wrist_external', 'both']
    labels = ['No later swaps', 'External twice', 'Wrist twice',
              'External → wrist', 'Wrist → external', 'Both at both times']
    fig, (left, right) = plt.subplots(1, 2, figsize=(14.4, 6.3), gridspec_kw=dict(width_ratios=[1.3, 1]))
    series = [('top15', -.23, '#a2b7c4', '15 s occupancy'), ('top30', 0, '#274b60', '30 s occupancy'),
              ('supported30', .23, '#4d8979', '30 s support + release')]
    for key, delta, color, label in series:
        values = [result['upper'][v][key] for v in views]
        ys = np.arange(len(views)) + delta
        left.barh(ys, values, height=.20, color=color, label=label)
        for y, value in zip(ys, values):
            left.text(value + total * .012, y, str(value), va='center', fontsize=10)
    left.set_yticks(np.arange(len(views)), labels)
    left.invert_yaxis()
    left.set_xlim(0, total * 1.10)
    left.set_xlabel(f'Trajectories / {total} per schedule')
    left.set_title('Upper-drawer outcomes', pad=13)
    left.spines[['top', 'right', 'left']].set_visible(False)
    left.tick_params(axis='y', length=0)
    matrix = [['external', 'external_wrist'], ['wrist_external', 'wrist']]
    values = np.array([[result['upper'][v]['top30'] for v in row] for row in matrix])
    right.imshow(values, cmap='Blues', vmin=0, vmax=total)
    for i, row in enumerate(matrix):
        for j, view in enumerate(row):
            data = result['upper'][view]
            color = 'white' if data['top30'] > total * .6 else '#182f3f'
            right.text(j, i - .07, f"{data['top30']}/{total}", ha='center', va='center', fontsize=21, color=color)
            right.text(j, i + .15, f"support + release: {data['supported30']}", ha='center', va='center', fontsize=10, color=color)
    right.set_xticks([0, 1], ['External', 'Wrist'])
    right.set_yticks([0, 1], ['External', 'Wrist'])
    right.set_xlabel('Camera swapped at 0.75 s')
    right.set_ylabel('Camera swapped at 0.50 s', labelpad=12)
    right.set_title('30 s occupancy with two later swaps', pad=13)
    right.tick_params(length=0)
    for spine in right.spines.values():
        spine.set_visible(False)
    fig.suptitle('Repeated or alternating camera swaps?', fontsize=20, y=.98)
    fig.text(.5, .91, 'Both cameras show 76 mm for the first 0.5 s. Every query retains both inputs; the real bottom drawer starts ≈160 mm open.',
             ha='center', fontsize=10.5)
    handles, legend = left.get_legend_handles_labels()
    fig.legend(handles, legend, loc='lower left', bbox_to_anchor=(.15, .075), ncol=3, frameon=False, fontsize=10)
    footer = ('Two layouts · four return postures · two gripper starts · eight seeds · two fresh model loads'
              if total == 128 else f'Partial collection check: {total} matched sextets; not the final cohort')
    fig.text(.5, .025, footer, ha='center', fontsize=10)
    fig.subplots_adjust(left=.16, right=.96, top=.80, bottom=.24, wspace=.65)
    fig.savefig(destination, dpi=150, facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    plot(Path(sys.argv[1]), Path(sys.argv[2]))
