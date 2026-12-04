# Supplementary Information: mitochondrial genome conformations of *Rutidosis leptorrhynchoides*

Supplementary information for:

> **Nuclear and organelle genomes for the endangered Australian perennial daisy, *Rutidosis leptorrhynchoides*; a case study for self-incompatibility and conservation.**
> Rebecca Jordan\*, Andreas Bachler\*, Leon Court, Christopher M. Hardy, Alexandra Pavlova, Andrew Young, Rahul Rane, Diana A. Robledo-Ruiz, Steve J. Sinclair, Paul Sunnucks, Tom Walsh, Gunjan Pandey.
> \*Joint first authors. Corresponding authors: Rebecca Jordan ([ORCID 0000-0002-4048-6792](https://orcid.org/0000-0002-4048-6792)) and Gunjan Pandey ([ORCID 0000-0002-3514-4624](https://orcid.org/0000-0002-3514-4624)).

This repository shows the long-read evidence for the mitochondrial genome conformations reported in the article. It includes the read alignments across the recombination junctions and an assembly graph. Everything here can be reproduced from public data with the code in `workflow/`.

![Supplementary figure](results/figures/FigS_mito_conformations.png)

**Figure.** **A.** The master circle (GenBank PQ762199.1) with its two direct repeats, and the large (148,501 bp) and small (73,604 bp) subgenomes drawn as the master intervals they contain. **B.** Assembly graph drawn with Bandage. **C.** Number of reads that span each join with at least 1 kb on both sides. Bars are HiFi reads (≥ 99% identity), with ONT reads in brackets. **D.** HiFi reads aligned across four of the joins (up to 30 shown per join). The shaded band is the repeated piece. Every read runs continuously through it into both flanks.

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
2. **Join references.** For every join, a reference was built from 5 kb of left flank, the repeated piece and 5 kb of right flank (`reference/join_references.fasta`, described in `reference/join_references.tsv`).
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

## 7. Reproducing the analysis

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

## Citation and licence

Please cite the article above (see `CITATION.cff`). Code is released under the MIT licence.
