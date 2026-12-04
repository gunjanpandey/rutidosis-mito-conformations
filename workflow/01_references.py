#!/usr/bin/env python3
"""Build the references used in this analysis from GenBank PQ762199.1.

Outputs (in reference/):
  large_subgenome_148501.fasta, small_subgenome_73604.fasta
  join_references.fasta / join_references.tsv  - one short reference per join (5 kb flank + repeated piece + 5 kb flank)
  mito_graph.gfa (+ _large, _small)             - assembly graph for Bandage

All coordinates are 1-based, inclusive, on PQ762199.1 and come from its repeat_region and misc_feature annotations.
Usage: 01_references.py data/PQ762199.1.fasta data/PQ762199.1.gb reference/
Python 3 standard library only.
"""
import sys, re, os

fasta, gb, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
M = ''.join(l.strip() for l in open(fasta) if not l.startswith('>')).upper()
N = len(M)
assert N == 286808, f'unexpected genome length {N}'
seg = lambda a, b: M[a - 1:b]

# --- repeated pieces, as annotated (repeat_region features) ---
PIECES = {
    'P688':  [(15037, 15724), (79740, 80427), (153344, 154031)],   # 688 bp, 3 copies
    'P5226': [(15725, 20950), (154032, 159257)],                   # 5,226 bp, 2 copies
    'P228':  [(20951, 21178), (94555, 94782), (159258, 159485)],   # 228 bp, 3 copies
    'P58561': [(21179, 79739), (94783, 153343)],                   # 58,561 bp, 2 copies
}
ann = {tuple(map(int, m)) for m in re.findall(r'repeat_region\s+(\d+)\.\.(\d+)', open(gb).read())}
for name, copies in PIECES.items():
    for c in copies:
        assert c in ann, f'{name} {c} not found among GenBank repeat_region features'
    assert len({seg(a, b) for a, b in copies}) == 1, f'copies of {name} differ'
assert re.search(r'misc_feature\s+79740\.\.153343', open(gb).read()), 'small subgenome feature not found'
# 6 kb repeat = P688 + P5226 + P228 : 15,037-21,178 and 153,344-159,485
# 59.5 kb repeat = P228 + P58561 + P688 : 20,951-80,427 and 94,555-154,031

def write_fasta(path, name, s):
    with open(path, 'w') as f:
        f.write(f'>{name}\n' + '\n'.join(s[i:i + 70] for i in range(0, len(s), 70)) + '\n')

# --- subgenomes ---
large = seg(1, 21178) + seg(159486, N)          # recombination between the two copies of the 6 kb repeat
small = seg(79740, 153343)                      # GenBank misc_feature "small circular subgenome"
assert len(large) == 148501 and len(small) == 73604
write_fasta(f'{out}/large_subgenome_148501.fasta', 'large_subgenome_148501', large)
write_fasta(f'{out}/small_subgenome_73604.fasta', 'small_subgenome_73604', small)

# --- join references: left flank (5 kb) + repeated piece + right flank (5 kb) ---
FL = 5000
SIX, P228, P688 = seg(15037, 21178), seg(20951, 21178), seg(15037, 15724)
left = {
    '1-15,036':           seg(15037 - FL, 15036),
    '...153,343':         seg(153344 - FL, 153343),
    '15,725-20,950':      seg(20951 - FL, 20950),
    '80,428-94,554':      seg(94555 - FL, 94554),
    '59.5 kb repeat':     seg(79740 - FL, 79739),   # last 5 kb of the 59.5 kb repeat
}
right = {
    '159,486+':           seg(159486, 159485 + FL),
    '21,179+':            seg(21179, 21178 + FL),
    '59.5 kb repeat':     seg(21179, 21178 + FL),   # first 5 kb of the 59.5 kb repeat
    '15,725-20,950':      seg(15725, 15724 + FL),
    '80,428-94,554':      seg(80428, 80427 + FL),
}
JOINS = [  # id, left, piece name, piece seq, right, evidence for, found in
    ('J01', '1-15,036',       '6 kb repeat', SIX,  '159,486+',       'large',    'large subgenome'),
    ('J02', '1-15,036',       '6 kb repeat', SIX,  '21,179+',        'master',   'master'),
    ('J03', '...153,343',     '6 kb repeat', SIX,  '159,486+',       'master',   'master'),
    ('J04', '...153,343',     '6 kb repeat', SIX,  '21,179+',        'excluded', 'excluded molecule'),
    ('J05', '1-15,036',       '688 bp',      P688, '15,725-20,950',  'large',    'master + large subgenome'),
    ('J06', '15,725-20,950',  '228 bp',      P228, '159,486+',       'large',    'master + large subgenome'),
    ('J07', '80,428-94,554',  '228 bp',      P228, '59.5 kb repeat', 'small',    'master + small subgenome'),
    ('J08', '59.5 kb repeat', '688 bp',      P688, '80,428-94,554',  'small',    'master + small subgenome'),
    ('J09', '15,725-20,950',  '228 bp',      P228, '59.5 kb repeat', 'master',   'master (and excluded molecule)'),
    ('J10', '59.5 kb repeat', '688 bp',      P688, '15,725-20,950',  'master',   'master (and excluded molecule)'),
]
with open(f'{out}/join_references.fasta', 'w') as fa, open(f'{out}/join_references.tsv', 'w') as tsv:
    tsv.write('join\tread_runs\tevidence_for\tfound_in\tpiece_start\tpiece_end\tlength\n')
    for j, l, pn, ps, r, ev, fi in JOINS:
        s = left[l] + ps + right[r]
        fa.write(f'>{j}\n' + '\n'.join(s[i:i + 70] for i in range(0, len(s), 70)) + '\n')
        tsv.write(f'{j}\t{l} > {pn} > {r}\t{ev}\t{fi}\t{FL + 1}\t{FL + len(ps)}\t{len(s)}\n')

# --- assembly graph: one node per distinct sequence, named by the master coordinates of its first copy ---
# colour = membership: red = large subgenome only, blue = small subgenome only, purple = both subgenomes
RED, BLUE, PURPLE = '#c1121f', '#0b4f8a', '#7b4fa0'
nodes = [('1–15,036', 1, 15036, 1, RED), ('15,037–15,724', 15037, 15724, 3, PURPLE),
         ('15,725–20,950', 15725, 20950, 2, RED), ('20,951–21,178', 20951, 21178, 3, PURPLE),
         ('21,179–79,739', 21179, 79739, 2, BLUE), ('80,428–94,554', 80428, 94554, 1, BLUE),
         ('159,486–286,808', 159486, N, 1, RED)]
n = [x[0] for x in nodes]
paths = {'master_286808':          [n[0], n[1], n[2], n[3], n[4], n[1], n[5], n[3], n[4], n[1], n[2], n[3], n[6]],
         'large_subgenome_148501': [n[0], n[1], n[2], n[3], n[6]],
         'small_subgenome_73604':  [n[1], n[5], n[3], n[4]]}
length = {x[0]: x[2] - x[1] + 1 for x in nodes}
assert sum(length[x] for x in paths['master_286808']) == N
assert sum(length[x] for x in paths['large_subgenome_148501']) == 148501
assert sum(length[x] for x in paths['small_subgenome_73604']) == 73604
links = {(a, b) for p in paths.values() for a, b in zip(p, p[1:] + p[:1])}
with open(f'{out}/mito_graph.gfa', 'w') as f:
    f.write('H\tVN:Z:1.0\n')
    for name, a, b, copies, col in nodes:
        f.write(f'S\t{name}\t{seg(a, b)}\tLN:i:{b - a + 1}\tDP:f:{copies}\tCL:z:{col}\n')
    for a, b in sorted(links): f.write(f'L\t{a}\t+\t{b}\t+\t0M\n')
    for name, p in paths.items(): f.write(f'P\t{name}\t{",".join(x + "+" for x in p)}\t*\n')
print('references written to', out)
