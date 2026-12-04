#!/usr/bin/env bash
# Export the supporting reads of each join (FASTQ) and their alignments to that join reference (BAM).
# Tools on PATH: seqkit, minimap2, samtools
set -euo pipefail
THREADS=${THREADS:-16}
# work/joinref/<join>.fasta is written by 03_count_joins.py
mkdir -p results/bam results/supporting_reads

for platform in hifi ont; do
  preset=map-$platform
  for ids in results/supporting_reads/${platform}_J*.txt; do
    j=$(basename "$ids" .txt | cut -d_ -f2)
    [ -s "$ids" ] || continue
    seqkit grep -f "$ids" work/mito_reads_${platform}.fastq | gzip > results/supporting_reads/${platform}_${j}.fastq.gz
    minimap2 -ax "$preset" -t "$THREADS" work/joinref/${j}.fasta results/supporting_reads/${platform}_${j}.fastq.gz \
      | samtools view -b -F 0x904 - | samtools sort -o results/bam/${platform}_${j}.bam
    samtools index results/bam/${platform}_${j}.bam
  done
done
cp reference/join_references.fasta results/bam/
samtools faidx results/bam/join_references.fasta
