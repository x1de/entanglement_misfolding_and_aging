# statistical_association

Statistical association workflows for testing the relationship between native non-covalent lasso entanglements (NCLEs) and age-associated structural changes in the yeast proteome.

## Primary entry points

Main notebooks are located in `analysis/`.

| Notebook | Required input | Aim |
| --- | --- | --- |
| `1_0_SC_Ent_Protein_level.ipynb` | `statistical_association/data/SC_Ent.pkl` | Test the association between age-associated structural-change proteins and the presence of NCLEs. |
| `1_1_SC_Ent_Residue_level.ipynb` | `statistical_association/data/SC_Ent.pkl` | Test the association between age-associated structural-change residues and entangled regions (within entangled proteins). |
| `2_Association_structural_change_abundance_increase.ipynb` | `statistical_association/data/protein_abundances` | Test the association between age-related structural change and abundance increase with age. |

## Data folder

Primary datasets and preprocessing resources are in `data/`.

| Path | Description |
| --- | --- |
| `data/SC_Ent.pkl` | Integrated dataset used by protein-level and residue-level NCLE association notebooks. |
| `data/protein_abundances/` | Protein abundance data and preprocessing files used for abundance-vs-structural-change association analysis. |

## Provenance

Which data in `data/` are raw and which are derived, and how the derived tables were generated. The two published input datasets for the association analyses are linked from the top-level README's "Data overview": a LiP-MS dataset (Molecular Cell) and an entanglement dataset (JMB).

At this commit no script or notebook in the repository generates `data/SC_Ent.pkl` or the five pickle tables in `data/protein_abundances/`: a repository-wide search for `to_pickle`, `to_csv` and `to_excel` matches `cg_sims/scripts/GQ.py` (writes per-trajectory G/Q CSVs and `EntInfo.pkl` outputs), the two `chirality` analysis notebooks (match-profile CSVs), a commented-out `df.to_pickle` line in notebook 2 and `statistical_association/data/export_open_formats.py` (reads each of those six tables and exports it as a CSV copy with the same stem next to the pickle, `SC_Ent.pkl` -> `SC_Ent.csv`) — no code writes the pickle tables in `data/` themselves. If the script that produced a table below still exists, add it to the repository and name it in that table's section.

### `data/SC_Ent.pkl` (derived)

The top-level README: "The above inputs are integrated into single pickle file datasets: `statistical_association/data/SC_Ent.pkl`".

<AUTHORS: how SC_Ent.pkl was generated: the script or step that produced it, and for each column which input dataset it comes from and what processing produced it>

### `data/protein_abundances/Protein_Abundance_control_sample.pkl`

Per-protein abundance values for the LiP-MS control sample: notebook 2's note says the analysis considers "protein detected in LiPMS on control sample and RNA sequencing experiments", and the notebook renames `Replicate 1`-`Replicate 3` to `O1`-`O3` and `Replicate 1.1`-`Replicate 3.1` to `Y1`-`Y3` ("first 3 numbers are Old. last 3 numbers are Young") and computes the old/young fold change from them.

<AUTHORS: raw (as exported from the LiP-MS dataset) or preprocessed; what the replicate values measure and in which unit>

### `data/protein_abundances/SGD2Uniprot.pkl`

SGDID to UniProt mapping; notebook 2 merges it on `SGDID` to add `Uniprot` to the abundance and peptide tables.

<AUTHORS: raw or derived; the source and date of the mapping>

### `data/protein_abundances/Normalization_factor.pkl`

Merged on `Accession` in notebook 2, which computes `FC_norm = df['FC'] / df['NormFactor']`; the comment above the read says "mRNA fold-change".

<AUTHORS: what NormFactor is, how it was computed, and from which input dataset>

### `data/protein_abundances/Normalized_LiP_peptides_significant.pkl`

LiP-MS peptides with significant old/young fold change (notebook 2: "LiP-data, peptide exhibit significant fold-change"); the unique UniProt accessions of this table define the structural-change (SC) protein set in notebook 2.

<AUTHORS: the normalization, the significance filter and any other processing that produced it from the LiP-MS data>

### `data/protein_abundances/AF_Yeast_entanglement.pkl`

Per-fragment table; notebook 2 reads it "to get protein length" and keeps only `Uniprot` and `length_AF`.

<AUTHORS: raw or derived; which input dataset it comes from, and the sources of `plddt`, `whGLN` and `entanglement_AF`>
