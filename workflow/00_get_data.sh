#!/usr/bin/env bash
# Download the mitochondrial genome and the ONT and HiFi reads, and clean the ONT reads.
# Tools on PATH: efetch (EDirect), prefetch + fasterq-dump (SRA Toolkit), porechop, filtlong, pigz
set -euo pipefail
THREADS=${THREADS:-32}
mkdir -p data/sra

# Mitochondrial genome (master circle)
efetch -db nuccore -id PQ762199.1 -format fasta > data/PQ762199.1.fasta
efetch -db nuccore -id PQ762199.1 -format gb    > data/PQ762199.1.gb

# Reads (original read names are kept in SRA)
for run in SRR32030511 SRR32030510 SRR32030509 SRR32030508 SRR32030507 SRR32030506; do
  prefetch --max-size u -O data/sra "$run"
  fasterq-dump --threads "$THREADS" --seq-defline '@$sn' --qual-defline '+' -O data/sra "data/sra/$run"
done

# ONT: the three runs are parts of one dataset; join them, remove adapters with Porechop
# (splitting reads that contain internal adapters, the Porechop default), then keep the best
# 135 Gb with Filtlong (mean read quality >= Q10, i.e. >= 90% mean accuracy).
cat data/sra/SRR32030511.fastq data/sra/SRR32030510.fastq data/sra/SRR32030509.fastq > data/ont_raw.fastq
porechop -i data/ont_raw.fastq -o data/ont_porechop.fastq --threads "$THREADS"
filtlong --min_mean_q 90 --target_bases 135000000000 data/ont_porechop.fastq > data/ont.fastq

# HiFi: used as submitted
cat data/sra/SRR32030508.fastq data/sra/SRR32030507.fastq data/sra/SRR32030506.fastq | pigz -p "$THREADS" > data/hifi.fastq.gz
