#!/usr/bin/env bash
# Draw the assembly graph with Bandage (headless). Tools on PATH: Bandage
set -euo pipefail
export QT_QPA_PLATFORM=offscreen
mkdir -p results/figures
OPTS="--width 2400 --colour custom --lengths --centre --fontsize 44 --nodewidth 16 --depwidth 0.35 --minnodlen 100
      --edgewidth 3 --edgelen 60 --edgecol #9aa1ad --outline 1 --outcol #ffffff --toutline 6 --iter 4"
Bandage image reference/mito_graph.gfa results/figures/mito_graph.png $OPTS
Bandage image reference/mito_graph.gfa results/figures/mito_graph.svg $OPTS
