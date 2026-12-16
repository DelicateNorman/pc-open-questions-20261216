"""Recreate the illustrative finite diagram using matplotlib 3.11.2."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from verify import example, stack, arm, D, O, R

fig, axes = plt.subplots(2, 2, figsize=(9, 4.65))
fig.subplots_adjust(left=.04, right=.96, top=.82, bottom=.085, wspace=.16, hspace=.19)
fig.text(.25, .935, 'Two inputs, depth 4', ha='center', size=14, weight='bold')
fig.text(.75, .935, 'After chronological erasure', ha='center', size=14, weight='bold')
fig.text(.25, .875, 'Only the coloured starts differ', ha='center', color='#455664', size=10)
fig.text(.75, .875, 'The two retained arcs stay apart', ha='center', color='#455664', size=10)

def draw(ax, path, colour, width):
    ax.plot(*zip(*path), color=colour, lw=width, marker='o', ms=width+1.9,
            solid_capstyle='round')

for (left,right), sign, col in zip(axes,(1,-1),('#9b3a0c','#006e71')):
    w = example(4,sign)
    k = w.index(arm(4,1))
    draw(left,w[k:],'#50617b',1.55)
    draw(left,w[:k+1],col,3)
    draw(right,w[k:],'#d3dae5',1.2)
    draw(right,stack(w),col,2.9)
    for ax in (left,right):
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_xlim(-.055,1.04)
        ax.set_ylim(-.294,.294)
        for p, offset, label in [(O,(-2,-13),'0'),(D,(0,-14),'D'),(R,(0,-14),'1')]:
            ax.annotate(label,xy=p,xytext=offset,textcoords='offset points',ha='center',
                        size=9,color='#29364a')
    right.annotate('A₁' if sign==1 else 'B₁', xy=arm(1,sign), xytext=(15,-4),
                   textcoords='offset points', color=col, weight='bold')
fig.savefig(Path(__file__).with_name('arcs.png'),dpi=150,facecolor='white')
