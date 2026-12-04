#!/usr/bin/env bash
# Select reads that come from the mitochondrial genome.
# Many reads hitting the mitochondrial genome are nuclear reads carrying short mitochondrion-like stretches;
# they are removed with the filters below.
#   ONT : at least 10% of the read length aligned to PQ762199.1
#   HiFi: at least one alignment to PQ762199.1 with >= 99% identity
# Tools on PATH: minimap2, seqkit, pigz
set -euo pipefail
THREADS=${THREADS:-32}
REF=data/PQ762199.1.fasta
mkdir -p work

minimap2 -x map-ont  -c --secondary=no -t "$THREADS" "$REF" data/ont.fastq       > work/ont_vs_master.paf
minimap2 -x map-hifi -c --secondary=no -t "$THREADS" "$REF" data/hifi.fastq.gz   > work/hifi_vs_master.paf

# ONT: sum aligned query length per read
awk -F'\t' '{len[$1]=$2; al[$1]+=$4-$3} END{for(r in len) if(al[r]/len[r]>=0.10) print r}' work/ont_vs_master.paf | sort > work/mito_reads_ont.ids
# HiFi: identity = matching bases / alignment block length
awk -F'\t' '$10/$11>=0.99{print $1}' work/hifi_vs_master.paf | sort -u > work/mito_reads_hifi.ids

seqkit grep -j "$THREADS" -f work/mito_reads_ont.ids  data/ont.fastq           -o work/mito_reads_ont.fastq
seqkit grep -j "$THREADS" -f work/mito_reads_hifi.ids data/hifi.fastq.gz       -o work/mito_reads_hifi.fastq
seqkit stats work/mito_reads_ont.fastq work/mito_reads_hifi.fastq
