#!/usr/bin/env python3
"""Supplementary figure. A: master circle and subgenomes; B: assembly graph (Bandage);
C: reads supporting each join (HiFi, ONT in brackets); D: HiFi reads at four joins.
Usage: 06_figure.py        (run from the repository root; needs matplotlib)"""
import random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.patches import Rectangle
import numpy as np

CAR, PRU, GRY, LIG, INK = '#c1121f', '#0b4f8a', '#8a909c', '#d9dce2', '#10131a'
COL = {'large': CAR, 'small': PRU, 'master': GRY, 'excluded': LIG}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 7, 'axes.linewidth': 0.6, 'axes.edgecolor': INK})
N, FL, FLANK_MIN = 286808, 5000, 1000

joins = [l.rstrip('\n').split('\t') for l in open('results/join_counts.tsv')][1:]
ref = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in list(open('reference/join_references.tsv'))[1:]}

fig = plt.figure(figsize=(7.2, 11.4))
gs = fig.add_gridspec(4, 1, height_ratios=[1.0, 1.35, 1.25, 1.9], hspace=0.42)

# A: map
ax = fig.add_subplot(gs[0])
rows = [(2.0, 'Master circle\n286,808 bp', [(1, N)], GRY),
        (1.0, 'Large subgenome\n148,501 bp', [(1, 21178), (159486, N)], CAR),
        (0.1, 'Small subgenome\n73,604 bp', [(79740, 153343)], PRU)]
for y, name, iv, col in rows:
    ax.add_patch(Rectangle((1, y - 0.09), N, 0.18, fill=False, lw=0.4, ec='#c8ccd3'))
    for a, b in iv: ax.add_patch(Rectangle((a, y - 0.09), b - a, 0.18, color=col, lw=0))
for a, b in [(15037, 21178), (153344, 159485)]: ax.add_patch(Rectangle((a, 1.86), b - a, 0.28, color=CAR, lw=0))
for a, b in [(20951, 80427), (94555, 154031)]: ax.add_patch(Rectangle((a, 1.72), b - a, 0.07, color=PRU, lw=0))
def arc(a, b, h, col, y0=2.16):
    t = np.linspace(0, 1, 60); ax.plot(a + (b - a) * t, y0 + h * 4 * t * (1 - t), color=col, lw=1)
arc(18100, 156400, 0.8, CAR); arc(50700, 124300, 0.4, PRU)
ax.text(N, 3.0, '6 kb repeat: 15,037–21,178 and 153,344–159,485', color=CAR, ha='right', fontsize=6.5)
ax.text(N, 2.72, '59.5 kb repeat: 20,951–80,427 and 94,555–154,031', color=PRU, ha='right', fontsize=6.5)
ax.set_xlim(-2000, N + 2000); ax.set_ylim(-0.2, 3.15)
ax.set_yticks([r[0] for r in rows]); ax.set_yticklabels([r[1] for r in rows], fontsize=6.5); ax.tick_params(axis='y', length=0)
ax.spines[['left', 'right', 'top']].set_visible(False)
ax.set_xticks([1, 50000, 100000, 150000, 200000, 250000, N]); ax.set_xticklabels(['1', '50 kb', '100 kb', '150 kb', '200 kb', '250 kb', '286,808'])
ax.set_title('A', loc='left', fontweight='bold', fontsize=10)

# B: Bandage
ax = fig.add_subplot(gs[1])
ax.imshow(mpimg.imread('results/figures/mito_graph.png')); ax.axis('off')
ax.set_title('B', loc='left', fontweight='bold', fontsize=10)
ax.text(0.5, -0.02, 'Assembly graph (Bandage); labels give node length, node width reflects copy number in the master. Red = large subgenome only,\n'
        'blue = small subgenome only, purple = shared. Nodes (first copy): 1–15,036; 15,037–15,724 (×3); 15,725–20,950 (×2); 20,951–21,178 (×3);\n'
        '21,179–79,739 (×2); 80,428–94,554; 159,486–286,808.',
        transform=ax.transAxes, va='top', ha='center', fontsize=6, color='#5b6170')

# C: counts
order = sorted(joins, key=lambda j: ['large', 'small', 'master', 'excluded'].index(j[2]))
ax = fig.add_subplot(gs[2].subgridspec(1, 2, width_ratios=[0.42, 0.58])[1])
ys = list(range(len(order)))[::-1]
hifi = [int(j[4]) for j in order]
ax.barh(ys, hifi, color=[COL[j[2]] for j in order], height=0.7)
xmax = max(hifi) * 1.42
for y, j in zip(ys, order): ax.text(int(j[4]) + xmax * 0.015, y, f'{int(j[4]):,}  (ONT {j[5]})', va='center', fontsize=6)
ax.set_yticks(ys); ax.set_yticklabels([j[1].replace('...', '…').replace(' > ', ' › ') for j in order], fontsize=6.3)
ax.set_xlim(0, xmax); ax.set_xlabel('HiFi reads spanning the join (≥1 kb each side, ≥99% identity)', fontsize=6.5)
ax.spines[['right', 'top']].set_visible(False)
ax.text(-0.78, 1.04, 'C', transform=ax.transAxes, fontweight='bold', fontsize=10)
ax.legend(handles=[Rectangle((0, 0), 1, 1, color=COL[k]) for k in ['large', 'small', 'master', 'excluded']],
          labels=['large subgenome', 'small subgenome', 'master', 'excluded molecule'], fontsize=6, frameon=False, loc='lower right')

# D: HiFi read stacks for J01, J03, J07, J09
aln = {}
for l in open('work/hifi_vs_joins.paf'):
    c = l.split('\t'); aln.setdefault((c[0], c[5]), []).append((int(c[7]) + 1, int(c[8])))
panels = [('J01', CAR, 'Large subgenome join'), ('J03', GRY, 'Master join (6 kb repeat)'),
          ('J07', PRU, 'Small subgenome join'), ('J09', GRY, 'Master join (228 bp piece)')]
sub = gs[3].subgridspec(2, 2, hspace=0.55, wspace=0.18)
random.seed(1)
for k, (jid, col, title) in enumerate(panels):
    ax = fig.add_subplot(sub[k // 2, k % 2])
    a, b = int(ref[jid][4]), int(ref[jid][5]); L = int(ref[jid][6])
    reads = [r.strip() for r in open(f'results/supporting_reads/hifi_{jid}.txt') if r.strip()]
    spans = []
    for r in random.sample(reads, min(30, len(reads))):
        ok = [s for s in aln.get((r, jid), []) if s[0] <= a - FLANK_MIN and s[1] >= b + FLANK_MIN]
        if ok: spans.append(ok[0])
    spans.sort()
    ax.axvspan(a, b, color=col, alpha=0.18, lw=0)
    for i, (s, e) in enumerate(spans): ax.plot([s, e], [i, i], color=col, lw=1.3, solid_capstyle='butt')
    l_name, p_name, r_name = ref[jid][1].split(' > ')
    ax.set_xlim(0, L); ax.set_ylim(-1, 31); ax.set_yticks([]); ax.spines[['left', 'right', 'top']].set_visible(False)
    ax.set_xticks([a / 2, (a + b) / 2, b + (L - b) / 2]); ax.set_xticklabels([l_name.replace('...', '…'), p_name, r_name], fontsize=6)
    ax.set_title(f'{title}: {len(reads):,} HiFi reads ({len(spans)} shown)', fontsize=7, loc='left')
    if k == 0: ax.text(0, 1.32, 'D', transform=ax.transAxes, fontweight='bold', fontsize=10)

fig.savefig('results/figures/FigS_mito_conformations.pdf', bbox_inches='tight')
fig.savefig('results/figures/FigS_mito_conformations.png', dpi=300, bbox_inches='tight')
print('results/figures/FigS_mito_conformations.{pdf,png}')
