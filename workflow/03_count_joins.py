#!/usr/bin/env python3
"""Count reads that support each join.

Each join reference is 5 kb of flank + a repeated piece + 5 kb of flank (reference/join_references.*).
Mitochondrial reads are aligned to each join reference separately (minimap2), so every join is tested
on its own. A read supports a join when ONE continuous alignment covers the whole repeated piece plus
>= 1 kb of flank on both sides. The flank sequences differ between joins, so a read from a molecule that
lacks the join cannot satisfy this. HiFi alignments must also have >= 99% identity.

Outputs: results/join_counts.tsv, results/supporting_reads/<platform>_<join>.txt, work/<platform>_vs_joins.paf
Usage: 03_count_joins.py [threads]      (minimap2 on PATH)
"""
import sys, subprocess, os
from collections import defaultdict

T = sys.argv[1] if len(sys.argv) > 1 else '32'
FLANK_MIN, HIFI_MIN_ID = 1000, 0.99
joins = [l.rstrip('\n').split('\t') for l in open('reference/join_references.tsv')][1:]
piece = {j[0]: (int(j[4]), int(j[5])) for j in joins}
os.makedirs('results/supporting_reads', exist_ok=True)
os.makedirs('work/joinref', exist_ok=True)

# one FASTA per join reference
name, seqs = None, {}
for l in open('reference/join_references.fasta'):
    if l.startswith('>'): name = l[1:].strip(); seqs[name] = []
    else: seqs[name].append(l.strip())
for n, s in seqs.items():
    with open(f'work/joinref/{n}.fasta', 'w') as f: f.write(f'>{n}\n{"".join(s)}\n')

counts = {}
for platform, preset, reads in [('hifi', 'map-hifi', 'work/mito_reads_hifi.fastq'),
                                ('ont', 'map-ont', 'work/mito_reads_ont.fastq')]:
    paf = f'work/{platform}_vs_joins.paf'
    open(paf, 'w').close()
    for j in joins:
        subprocess.run(f'minimap2 -x {preset} -c -t {T} work/joinref/{j[0]}.fasta {reads} >> {paf}',
                       shell=True, check=True, stderr=subprocess.DEVNULL)
    support = defaultdict(set)
    for l in open(paf):
        c = l.split('\t')
        read, ref, ts, te, match, block = c[0], c[5], int(c[7]) + 1, int(c[8]), int(c[9]), int(c[10])
        if platform == 'hifi' and match / block < HIFI_MIN_ID:
            continue
        a, b = piece[ref]
        if ts <= a - FLANK_MIN and te >= b + FLANK_MIN:
            support[ref].add(read)
    for j in joins:
        counts[(platform, j[0])] = len(support[j[0]])
        with open(f'results/supporting_reads/{platform}_{j[0]}.txt', 'w') as f:
            f.write(''.join(r + '\n' for r in sorted(support[j[0]])))

with open('results/join_counts.tsv', 'w') as f:
    f.write('join\tread_runs\tevidence_for\tfound_in\thifi_reads\tont_reads\n')
    for j in joins:
        f.write(f'{j[0]}\t{j[1]}\t{j[2]}\t{j[3]}\t{counts[("hifi", j[0])]}\t{counts[("ont", j[0])]}\n')
print(open('results/join_counts.tsv').read())
