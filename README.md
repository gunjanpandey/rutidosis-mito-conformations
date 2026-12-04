# Supplementary Information: mitochondrial genome conformations of *Rutidosis leptorrhynchoides*

Supplementary information for:

> **Nuclear and organelle genomes for the endangered Australian perennial daisy, *Rutidosis leptorrhynchoides*; a case study for self-incompatibility and conservation.**
> Rebecca Jordan\*, Andreas Bachler\*, Leon Court, Christopher M. Hardy, Alexandra Pavlova, Andrew Young, Rahul Rane, Diana A. Robledo-Ruiz, Steve J. Sinclair, Paul Sunnucks, Tom Walsh, Gunjan Pandey.
> \*Joint first authors. Corresponding authors: Rebecca Jordan ([ORCID 0000-0002-4048-6792](https://orcid.org/0000-0002-4048-6792)) and Gunjan Pandey ([ORCID 0000-0002-3514-4624](https://orcid.org/0000-0002-3514-4624)).

This repository shows the long-read evidence for the mitochondrial genome conformations reported in the article. It includes the read alignments across the recombination junctions and an assembly graph. Everything here can be reproduced from public data with the code in `workflow/`.

**Contents:** [Figure](#supplementary-figure) · [1. Molecules tested](#1-molecules-tested) · [2. Approach](#2-approach) · [3. Data](#3-data) · [4. Methods](#4-methods) · [5. Results](#5-results) · [6. Files](#6-files) · [7. Viewing the alignments](#7-viewing-the-alignments) · [8. Reproducing the analysis](#8-reproducing-the-analysis) · [9. Notes](#9-notes)

## Supplementary figure

![Supplementary figure](results/figures/FigS_mito_conformations.png)

PDF version: [`results/figures/FigS_mito_conformations.pdf`](results/figures/FigS_mito_conformations.pdf)

**Supplementary Figure. Long-read evidence for the master circle and the two subgenomic conformations of the *Rutidosis leptorrhynchoides* mitochondrial genome.**

**(A) Genome organisation.**
- **Master circle:** the 286,808 bp sequence (GenBank PQ762199.1), drawn linear from position 1 (grey bar).
- **6.1 kb direct repeat:** two identical copies at 15,037–21,178 and 153,344–159,485, shown as red blocks joined by a red arc.
- **59.5 kb direct repeat:** two identical copies at 20,951–80,427 and 94,555–154,031, shown as blue bars joined by a blue arc.
- **Large subgenome (148,501 bp, red):** produced by recombination between the two copies of the 6.1 kb repeat. It comprises 1–21,178 and 159,486–286,808.
- **Small subgenome (73,604 bp, blue):** produced by recombination between the two copies of the 59.5 kb repeat. It comprises 79,740–153,343, which is the GenBank feature "small circular subgenome".
- **Shared pieces:** the two repeats overlap at a 688 bp segment (copies at 15,037–15,724, 79,740–80,427 and 153,344–154,031) and a 228 bp segment (copies at 20,951–21,178, 94,555–94,782 and 159,258–159,485). Each is present in three copies.

**(B) Assembly graph of the mitochondrial genome, visualised with Bandage v0.9.0.**
- **Nodes:** each node is a distinct sequence and is labelled with its length. Node width is proportional to its copy number in the master circle.
- **Node coordinates** (first copy, with copy number):
  - 1–15,036 (15,036 bp)
  - 15,037–15,724 (688 bp, ×3)
  - 15,725–20,950 (5,226 bp, ×2)
  - 20,951–21,178 (228 bp, ×3)
  - 21,179–79,739 (58,561 bp, ×2)
  - 80,428–94,554 (14,127 bp)
  - 159,486–286,808 (127,323 bp)
- **Colours:**
  - red: present only in the large subgenome;
  - blue: present only in the small subgenome;
  - purple: present in both subgenomes.
- **Edges:** the master circle traverses every node. The large and small subgenomes correspond to the red and blue loops, which are connected through the shared purple nodes.

**(C) Read support for each junction.**
- **Junction:** a repeated segment together with the unique sequence flanking it. Labels read left flank › repeated segment › right flank. "59.5 kb repeat" denotes the internal 58,561 bp segment of that repeat.
- **Rule:** a read supports a junction when a single continuous alignment spans the entire repeated segment and extends at least 1 kb into both flanks.
- **Read sets:**
  - **HiFi bars:** PacBio HiFi reads with ≥ 99% alignment identity, from SRR32030506–SRR32030508.
  - **ONT counts (in brackets):** from SRR32030509–SRR32030511, after Porechop adapter removal and Filtlong selection.
- **Colour indicates the molecule each junction reports on:**
  - **Large subgenome (red):**
    - 1–15,036 › 6 kb repeat › 159,486+ is specific to the large subgenome: 761 HiFi (42 ONT) reads.
    - 1–15,036 › 688 bp › 15,725–20,950 is shared by the master and the large subgenome: 1,204 (51).
    - 15,725–20,950 › 228 bp › 159,486+ is shared by the master and the large subgenome: 1,200 (60).
  - **Small subgenome (blue):** shared by the master and the small subgenome.
    - 80,428–94,554 › 228 bp › 59.5 kb repeat: 1,095 (40).
    - 59.5 kb repeat › 688 bp › 80,428–94,554: 816 (25).
  - **Master (grey):** found only in the master circle.
    - 1–15,036 › 6 kb repeat › 21,179+: 13 (1).
    - …153,343 › 6 kb repeat › 159,486+: 37 (12).
    - 15,725–20,950 › 228 bp › 59.5 kb repeat: 24 (1).
    - 59.5 kb repeat › 688 bp › 15,725–20,950: 58 (12).
  - **Control (light grey):** …153,343 › 6 kb repeat › 21,179+ is present in neither subgenome nor the master: 1 (0).
- **Comparison:** the subgenome junctions are supported by 14–58 times more reads than the master-only junctions at the same repeat. So both subgenomes are abundant, and the master circle is present at low frequency.

**(D) HiFi reads aligned across four junctions.**
- **Panels:**
  - **Top left (large subgenome):** 1–15,036 › 6 kb repeat › 159,486+.
  - **Top right (master):** …153,343 › 6 kb repeat › 159,486+.
  - **Bottom left (small subgenome):** 80,428–94,554 › 228 bp › 59.5 kb repeat.
  - **Bottom right (master):** 15,725–20,950 › 228 bp › 59.5 kb repeat.
- **Axes:** each panel shows a junction reference made of 5 kb of left flank, the repeated segment (shaded band) and 5 kb of right flank. Each horizontal line is one HiFi read's continuous alignment.
- **Reads shown:** a random subset of up to 30 supporting reads, out of the total given in each panel title. Every read shown spans the whole repeated segment and continues into both flanks.

---

## 1. Molecules tested

Coordinates are on the master circle PQ762199.1 (286,808 bp) and come from its GenBank `repeat_region` and `misc_feature` annotations.

| Molecule | Size | Composition (master coordinates) |
|---|---|---|
| Master circle | 286,808 bp | 1–286,808 |
| Large subgenome | 148,501 bp | 1–21,178 + 159,486–286,808 (recombination between the two copies of the 6 kb repeat) |
| Small subgenome | 73,604 bp | 79,740–153,343 (GenBank feature "small circular subgenome"; recombination between the two copies of the 59.5 kb repeat) |

The two repeats are made of annotated pieces whose copies are identical:

| Repeat | Copy 1 | Copy 2 | Pieces |
|---|---|---|---|
| 6 kb repeat | 15,037–21,178 | 153,344–159,485 | 688 bp + 5,226 bp + 228 bp |
| 59.5 kb repeat | 20,951–80,427 | 94,555–154,031 | 228 bp + 58,561 bp + 688 bp |

The 688 bp piece (15,037–15,724; 79,740–80,427; 153,344–154,031) and the 228 bp piece (20,951–21,178; 94,555–94,782; 159,258–159,485) are each present three times.

## 2. Approach

The repeat copies are identical, so a read can show which molecule it came from only by crossing a whole repeated piece and continuing into the unique sequence on both sides. A **join** is a specific arrangement of left flank, repeated piece and right flank. Each molecule has its own set of joins (table below), so the relative numbers of reads at different joins show which molecules are present.

The 59.5 kb repeat is longer than any read. The joins that tell the small subgenome apart from the master are therefore tested at the short pieces (228 bp and 688 bp) that form the ends of that repeat. Ordinary HiFi reads cross these easily.

## 3. Data

| Data | Accession | Notes |
|---|---|---|
| Mitochondrial genome (master circle) | [PQ762199.1](https://www.ncbi.nlm.nih.gov/nuccore/PQ762199.1) | 286,808 bp |
| BioProject / BioSample | [PRJNA1179674](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1179674) / [SAMN44500266](https://www.ncbi.nlm.nih.gov/biosample/SAMN44500266) | isolate AG116_Rl617_1_P2 |
| PacBio Revio HiFi | SRR32030508, SRR32030507, SRR32030506 | 311.5 Gb, mean read length about 18.6 kb, used as submitted |
| ONT PromethION | SRR32030511, SRR32030510, SRR32030509 | 253.8 Gb as submitted; see below |

**ONT reads.** The three ONT runs are equal parts of one dataset, split for submission, so they are joined first. Adapters were removed with Porechop, splitting reads at internal adapters. The best 135 Gb were then kept with Filtlong (mean read quality ≥ Q10). The resulting read set has 2,089,958 reads (135.0 Gb, shortest read 42,309 bp). `workflow/00_get_data.sh` performs these steps.

SRA keeps the original read names, so the read names listed in `results/supporting_reads/` can be found directly in the SRA runs.

## 4. Methods

1. **Mitochondrial reads.** All reads were aligned to PQ762199.1 with minimap2 (`map-hifi` or `map-ont`). Many reads that hit the mitochondrial genome are nuclear reads carrying short mitochondrion-like stretches, so reads were kept only if:
   - **HiFi:** at least one alignment had ≥ 99% identity. This kept 53,102 reads (median 18.7 kb).
   - **ONT:** at least 10% of the read length aligned. This kept 1,216 reads.
2. **Join references.** For every join, a reference was built from 5 kb of left flank, the repeated piece and 5 kb of right flank (`reference/join_references.fasta`, described in `reference/join_references.tsv`). The repeated piece always occupies positions 5,001 to 5,000 + its length. All segments are taken from PQ762199.1 (coordinates below). Copies of a repeated piece are identical, so the copy used does not matter.

   | Join | Left flank (5 kb) | Repeated piece | Right flank (5 kb) | Reference length |
   |---|---|---|---|---:|
   | J01 | 10,037–15,036 | 15,037–21,178 (6 kb repeat) | 159,486–164,485 | 16,142 |
   | J02 | 10,037–15,036 | 15,037–21,178 (6 kb repeat) | 21,179–26,178 | 16,142 |
   | J03 | 148,344–153,343 | 153,344–159,485 (6 kb repeat) | 159,486–164,485 | 16,142 |
   | J04 | 148,344–153,343 | 15,037–21,178 (6 kb repeat) | 21,179–26,178 | 16,142 |
   | J05 | 10,037–15,036 | 15,037–15,724 (688 bp) | 15,725–20,724 | 10,688 |
   | J06 | 15,951–20,950 | 20,951–21,178 (228 bp) | 159,486–164,485 | 10,228 |
   | J07 | 89,555–94,554 | 20,951–21,178 (228 bp) | 21,179–26,178 | 10,228 |
   | J08 | 74,740–79,739 | 15,037–15,724 (688 bp) | 80,428–85,427 | 10,688 |
   | J09 | 15,951–20,950 | 20,951–21,178 (228 bp) | 21,179–26,178 | 10,228 |
   | J10 | 74,740–79,739 | 15,037–15,724 (688 bp) | 15,725–20,724 | 10,688 |

   The 74,740–79,739 flank is the last 5 kb of the 58,561 bp segment of the 59.5 kb repeat, and 21,179–26,178 is its first 5 kb. Both copies of that segment are identical.
3. **Counting.** The mitochondrial reads were aligned to each join reference separately with minimap2. A read **supports** a join when one continuous alignment covers the entire repeated piece plus at least 1 kb of flank on each side. HiFi alignments must also have ≥ 99% identity. Because the flanking sequences differ between joins, a read from a molecule that lacks the join cannot meet this condition. No read supports two different arrangements of the same repeat.
4. **Assembly graph.** A graph with one node for each distinct sequence and edges following the master circle was written as GFA (`reference/mito_graph.gfa`, which includes paths for the three molecules) and drawn with Bandage.

## 5. Results

| Join | Read runs | Present in | HiFi reads | ONT reads |
|---|---|---|---:|---:|
| J01 | 1–15,036 › 6 kb repeat › 159,486+ | large subgenome | **761** | 42 |
| J05 | 1–15,036 › 688 bp › 15,725–20,950 | master + large subgenome | **1,204** | 51 |
| J06 | 15,725–20,950 › 228 bp › 159,486+ | master + large subgenome | **1,200** | 60 |
| J07 | 80,428–94,554 › 228 bp › 59.5 kb repeat | master + small subgenome | **1,095** | 40 |
| J08 | 59.5 kb repeat › 688 bp › 80,428–94,554 | master + small subgenome | **816** | 25 |
| J02 | 1–15,036 › 6 kb repeat › 21,179+ | master | 13 | 1 |
| J03 | …153,343 › 6 kb repeat › 159,486+ | master | 37 | 12 |
| J09 | 15,725–20,950 › 228 bp › 59.5 kb repeat | master | 24 | 1 |
| J10 | 59.5 kb repeat › 688 bp › 15,725–20,950 | master | 58 | 12 |
| J04 | …153,343 › 6 kb repeat › 21,179+ | neither subgenome nor master (control) | 1 | 0 |

- **Master circle: present at low frequency.** Joins found only in the master are supported by 13–58 HiFi reads each.
- **Large subgenome (148,501 bp): abundant.** Its own join (J01) is supported by 761 HiFi reads, about 20 to 60 times the master joins at the same repeat. J05 and J06, which it shares with the master, carry about 1,200 reads each.
- **Small subgenome (73,604 bp): abundant.** J07 and J08, which it shares with the master, carry 1,095 and 816 HiFi reads. That is 14 to 45 times the master-only joins at the same repeat ends (J09, J10), so most of these reads must come from the small subgenome.
- **The control join (J04) is essentially absent:** 1 HiFi read and 0 ONT reads. This is the arrangement that would join the two copies of the 6 kb repeat the other way round.

ONT ultra-long reads show the same pattern as HiFi, with smaller numbers.

## 6. Files

| Path | Content |
|---|---|
| `reference/large_subgenome_148501.fasta`, `reference/small_subgenome_73604.fasta` | Subgenome sequences |
| `reference/join_references.fasta`, `.tsv` | The ten join references and their definitions |
| `reference/mito_graph.gfa` | Assembly graph, with paths for the master, large and small subgenome |
| `results/join_counts.tsv` | Read counts per join (table above) |
| `results/supporting_reads/<platform>_<join>.txt` | Names of the supporting reads (as in SRA) |
| `results/supporting_reads/<platform>_<join>.fastq.gz` | The supporting reads |
| `results/bam/<platform>_<join>.bam` (+ `.bai`) | Supporting reads aligned to their join reference. Open in IGV with `results/bam/join_references.fasta` |
| `results/figures/` | Supplementary figure (PDF, PNG) and Bandage graph (PNG, SVG) |
| `config/accessions.tsv` | GenBank, BioProject, BioSample and SRA accessions used |

**Columns of `results/join_counts.tsv`:**
- `join`: join identifier (J01–J10).
- `read_runs`: left flank › repeated piece › right flank.
- `evidence_for`: the molecule the join reports on (`large`, `small`, `master` or `excluded`).
- `found_in`: every molecule that contains the join.
- `hifi_reads`, `ont_reads`: number of supporting reads.

**Columns of `reference/join_references.tsv`:**
- `join`, `read_runs`, `evidence_for`, `found_in`: as above.
- `piece_start`, `piece_end`: position of the repeated piece within the join reference.
- `length`: length of the join reference.

**`reference/mito_graph.gfa`** contains:
- one `S` line per node, with the sequence, length (`LN`), copy number in the master (`DP`) and display colour (`CL`);
- `L` lines for the edges;
- `P` lines for the paths of the master circle, the large subgenome and the small subgenome.

It can be opened directly in Bandage.

## 7. Viewing the alignments

The BAM files are small and self-contained. To inspect the reads at a join in [IGV](https://igv.org/app/) (desktop or web):

1. **Genome:** load `results/bam/join_references.fasta` (index `join_references.fasta.fai`).
2. **Alignments:** load `results/bam/<platform>_<join>.bam` (index `.bam.bai`), e.g. `hifi_J01.bam`.
3. **Navigate:** go to the join name (e.g. `J01`). The repeated piece starts at position 5,001; its end is given in `reference/join_references.tsv`. Every read in the file crosses it and extends at least 1 kb on both sides.

With samtools: `samtools view results/bam/hifi_J07.bam | cut -f1,3,4,6 | head`.

## 8. Reproducing the analysis

The following programs must be on `PATH` (the versions used are shown; `env/environment.yml` gives a conda environment with them):

| Program | Version |
|---|---|
| EDirect (`efetch`) | any recent |
| SRA Toolkit (`prefetch`, `fasterq-dump`) | 3.0.2 |
| Porechop | 0.2.4 |
| Filtlong | 0.2.1 |
| minimap2 | 2.28 |
| samtools | 1.18 |
| SeqKit | 2.13.0 |
| pigz | 2.8 |
| Bandage | 0.9.0 |
| Python | 3.11, with matplotlib 3.6 (for the figure only) |

Then, from the repository root:

```bash
THREADS=32 bash run_all.sh
```

or step by step:

```bash
bash    workflow/00_get_data.sh                     # genome + reads; ONT parts joined, Porechop, Filtlong
python3 workflow/01_references.py data/PQ762199.1.fasta data/PQ762199.1.gb reference
bash    workflow/02_select_mito_reads.sh            # mitochondrial HiFi and ONT reads
python3 workflow/03_count_joins.py 32               # join counts and supporting read names
bash    workflow/04_export_reads_bams.sh            # supporting reads (FASTQ) and BAMs
bash    workflow/05_bandage.sh                      # assembly graph image
python3 workflow/06_figure.py                       # supplementary figure
```

Downloads and intermediate files go to `data/` and `work/`, which are not tracked. About 600 GB of free disk space is needed for the raw reads. Step 02 is the longest step; it reads every HiFi and ONT read once.

Expected run time: step 02 takes about 20–30 minutes per platform with 32 threads (dominated by reading the compressed reads). All other steps take minutes.

## 9. Notes

- **Repeat copies are identical.** Each repeated piece has identical copies in PQ762199.1, so a read cannot be assigned to a molecule from the repeat itself. Assignment rests only on the unique flanking sequence, which is why every read must extend at least 1 kb into both flanks.
- **Why short pieces are used for the small subgenome.** The 59.5 kb repeat is longer than any read, so no read can span it completely. The junctions that separate the small subgenome from the master circle are tested at the 228 bp and 688 bp pieces that form the ends of this repeat. Any HiFi read can span these.
- **Shared junctions.** Junctions present in both the master and a subgenome (J05–J08) count reads from both molecules. The abundance of a subgenome is shown by how far these counts exceed the master-only junctions at the same repeat ends (J02, J03, J09, J10).
- **Read selection.** The identity (HiFi) and aligned-fraction (ONT) filters remove nuclear reads that carry short mitochondrion-like insertions. Without them, these reads would dominate any read depth along the genome.

## Citation and licence

Please cite the article above (see `CITATION.cff`). Code is released under the MIT licence.
