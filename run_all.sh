#!/usr/bin/env bash
# Run the whole analysis from the repository root. Required tools must be on PATH (see README).
set -euo pipefail
export THREADS=${THREADS:-32}
bash workflow/00_get_data.sh
python3 workflow/01_references.py data/PQ762199.1.fasta data/PQ762199.1.gb reference
bash workflow/02_select_mito_reads.sh
python3 workflow/03_count_joins.py "$THREADS"
bash workflow/04_export_reads_bams.sh
bash workflow/05_bandage.sh
python3 workflow/06_figure.py
