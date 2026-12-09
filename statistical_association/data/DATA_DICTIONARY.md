# Data dictionary

Meanings and units of every column of the shared data tables in `statistical_association/data/`:
`SC_Ent.pkl` and the five tables in `protein_abundances/`. These are the inputs the
top-level README lists for the three association notebooks (`1_0_SC_Ent_Protein_level.ipynb`
and `1_1_SC_Ent_Residue_level.ipynb` read `statistical_association/data/SC_Ent.pkl`;
`2_Association_structural_change_abundance_increase.ipynb` reads
`statistical_association/data/protein_abundances`).

The table under each file lists that file's columns (generated from the file). Notes under
each table quote the notebook code that shows a column's meaning; where no code defines a
column, its meaning and unit are left to the authors at an `<AUTHORS: ...>` marker.

Residue numbers in the residue-list columns of `SC_Ent.pkl` index the protein's residues
from 1 to `length_AF`: notebook 1_1 sets `length = row['length_AF']`, takes the residue
sets from `clustered_entangled_residues` and `Cutsite_residues`, and expands them over
`for i in range(1, length+1)`.

## SC_Ent.pkl

Per-protein table (2,256 rows x 12 columns) read by `1_0_SC_Ent_Protein_level.ipynb`
(protein-level association between structural change and entanglement) and
`1_1_SC_Ent_Residue_level.ipynb` (residue-level regression on entangled proteins only).

`statistical_association/data/SC_Ent.pkl`: 2,256 rows x 12 columns

| Column | Type | Example | Unit | Meaning |
| --- | --- | --- | --- | --- |
| `SGDID` | text | S000002468 | n/a | <AUTHORS: meaning> |
| `Uniprot` | text | Q12298 | n/a | <AUTHORS: meaning> |
| `SC` | number | 0 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `length_AF` | number | 539 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `entangled` | number | 1 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `asphericity` | number | 0.13996817118382301 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `fraction_idp` | number | 0.011131725417439703 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Knot` | number | 0 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `cov_lasso` | number | 0 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `entangled_residues` | list | [26, 27, 28, ...] (246 items) | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Cutsite_residues` | list | [] | <AUTHORS: unit> | <AUTHORS: meaning> |
| `clustered_entangled_residues` | list | [27, 31, 34, ...] (114 items) | <AUTHORS: unit> | <AUTHORS: meaning> |

Notes:

- `SGDID`: SGD identifier (e.g. `S000002468`); `Uniprot`: UniProt accession (e.g. `Q12298`).
- `SC`: binary structural-change label. Notebook 1_0 "aims to calculate the association
  between structural change and entanglement" and counts `df_SC_Ent.SC==1` as "SC" against
  "Non-SC" in its contingency table. `<AUTHORS: the operational definition of a
  structural-change protein (which criterion, on which dataset)>`
- `entangled`: binary entanglement flag. Notebook 1_0's contingency rows are
  "Entangled"/"Non-entangled" from `df_SC_Ent.entangled`, and notebook 1_1 keeps
  `df_all[df_all['entangled']==1]` ("Only select entangled proteins"); the top-level README
  describes the tested association as "native non-covalent lasso entanglements (NCLEs) and
  age-associated structural changes". `<AUTHORS: how entanglement status was determined and
  on which structures>`
- `length_AF`: integer protein length, the length confounder ("Standardize 'length_AF'
  using z-score"; `smf.logit('SC ~ entangled + length_z')`). `<AUTHORS: what the length is
  measured on and its unit>`
- `asphericity`: `<AUTHORS: definition and how it was computed (float values 0.007-0.985)>`
- `fraction_idp`: `<AUTHORS: definition and how it was computed (values 0.0-1.0)>`
- `Knot`: `<AUTHORS: meaning (0 for every row of the shared table)>`
- `cov_lasso`: `<AUTHORS: meaning (0 for every row of the shared table)>`
- `entangled_residues`: list of residue numbers; empty list where the protein has none.
  This column is not used in the code of either notebook (it appears only in their printed
  table output). `<AUTHORS: meaning and how it differs from clustered_entangled_residues>`
- `Cutsite_residues`: list of residue numbers of cut sites. Notebook 1_1 builds the
  residue-level outcome from it: `cutsites = set(row['Cutsite_residues'])` -> `is_cutsite`,
  regressed as `smf.logit('is_cutsite ~ is_entangled + length_z')` and described as residues
  that "exhibit alter proteolytic assessibility". `<AUTHORS: the operational definition of a
  cutsite residue>`
- `clustered_entangled_residues`: list of residue numbers used as the entangled residue set
  in notebook 1_1 (`entangled = set(row['clustered_entangled_residues'])`).
  `<AUTHORS: how the clustered residues are derived from the entanglement calls>`

## protein_abundances/AF_Yeast_entanglement.pkl

Per-fragment table (6,039 rows x 7 columns); notebook 2 reads it "to get protein length"
and keeps only `Uniprot` and `length_AF`.

`statistical_association/data/protein_abundances/AF_Yeast_entanglement.pkl`: 6,039 rows x 7 columns

| Column | Type | Example | Unit | Meaning |
| --- | --- | --- | --- | --- |
| `Uniprot` | text | A0A023PYF4 | n/a | <AUTHORS: meaning> |
| `fragment` | text | F1 | n/a | <AUTHORS: meaning> |
| `uniprot_fragment` | text | A0A023PYF4-F1 | n/a | <AUTHORS: meaning> |
| `length_AF` | number | 145 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `plddt` | number | 32.813586206896545 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `whGLN` | text | No | n/a | <AUTHORS: meaning> |
| `entanglement_AF` | text | No | n/a | <AUTHORS: meaning> |

Notes:

- `Uniprot`: UniProt accession (e.g. `A0A023PYF4`); `fragment`: fragment label (`F1`, ...);
  `uniprot_fragment`: accession and fragment joined (`A0A023PYF4-F1`).
  `<AUTHORS: what a fragment is and how proteins are split into fragments>`
- `length_AF`: protein length, used in notebook 2 as the length covariate (`length_z`).
- `plddt`: `<AUTHORS: meaning and how it is averaged (float values 28.21-98.53)>`
- `whGLN`: `<AUTHORS: meaning (string values; 'No' in the first rows)>`
- `entanglement_AF`: `<AUTHORS: meaning (string values; 'No' in the first rows)>`

## protein_abundances/Normalization_factor.pkl

Table of 6,571 rows x 2 columns; notebook 2 merges it on `Accession` and computes
`FC_norm = df['FC']/df['NormFactor']`; the comment above the read says "mRNA fold-change".

`statistical_association/data/protein_abundances/Normalization_factor.pkl`: 6,571 rows x 2 columns

| Column | Type | Example | Unit | Meaning |
| --- | --- | --- | --- | --- |
| `Accession` | text | Q0010 | n/a | <AUTHORS: meaning> |
| `NormFactor` | number | 1.0 | <AUTHORS: unit> | <AUTHORS: meaning> |

Notes:

- `Accession`: protein identifier (e.g. `Q0010`).
- `NormFactor`: the factor dividing the protein abundance fold change in notebook 2.
  `<AUTHORS: exact definition, how it was computed, and from which input dataset (notebook
  2's comment says "mRNA fold-change")>`

## protein_abundances/Normalized_LiP_peptides_significant.pkl

Table of 1,272 rows x 11 columns of LiP-MS peptides with significant old/young fold change
(notebook 2: "LiP-data, peptide exhibit significant fold-change"); notebook 2 takes the
unique `Uniprot` values of this table as the structural-change (SC) protein set.

`statistical_association/data/protein_abundances/Normalized_LiP_peptides_significant.pkl`: 1,272 rows x 11 columns

| Column | Type | Example | Unit | Meaning |
| --- | --- | --- | --- | --- |
| `peptides` | text | RPTSAYFLYLQDHR | n/a | <AUTHORS: meaning> |
| `proteotypicity` | number | 1 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `trypticity` | text | FT | n/a | <AUTHORS: meaning> |
| `Start AA` | number | 44 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `End AA` | number | 59 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Protein name` | text | ABF2 | n/a | <AUTHORS: meaning> |
| `Description` | text | ABF2 SGDID:S000004676, Chr XII... | n/a | <AUTHORS: meaning> |
| `Protein abundance change old/young` | number | 1.0 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Normalized peptide abundance ratio old/young` | number | 1249.3848904973106 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `qvalue old/young` | number | 0.0112463347842569 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `SGDID` | text | S000004676 | n/a | <AUTHORS: meaning> |

Notes:

- `peptides`: peptide sequence (e.g. `RPTSAYFLYLQDHR`); `Start AA`/`End AA`: peptide start
  and end residue numbers; `Protein name`: protein name (`ABF2`); `Description`: SGD
  description line ("ACC1 SGDID:S000005299, Chr XIV from 661374-654673, ..."); `SGDID`: SGD
  identifier.
- `Protein abundance change old/young`, `Normalized peptide abundance ratio old/young`,
  `qvalue old/young`: old/young abundance ratios and q-value (`qvalue` values 2.45e-05 to
  0.04999). `<AUTHORS: definitions and units of the two ratios, the normalization applied,
  and the significance criterion that selected these rows>`
- `proteotypicity`: integer; 1 in every row of the shared table. `<AUTHORS: definition>`
- `trypticity`: string; first rows are `FT`. `<AUTHORS: definition>`

## protein_abundances/Protein_Abundance_control_sample.pkl

Table of 2,639 rows x 9 columns of per-protein abundance values: notebook 2's note says the
analysis considers "protein detected in LiPMS on control sample and RNA sequencing
experiments", and it treats `Replicate 1`-`Replicate 3` as old and `Replicate 1.1`-
`Replicate 3.1` as young ("first 3 numbers are Old. last 3 numbers are Young"), computing
`fc = np.mean(O) / np.mean(Y)` per protein.

`statistical_association/data/protein_abundances/Protein_Abundance_control_sample.pkl`: 2,639 rows x 9 columns

| Column | Type | Example | Unit | Meaning |
| --- | --- | --- | --- | --- |
| `Accession` | text | YPL019C | n/a | <AUTHORS: meaning> |
| `Description` | text | VTC3 SGDID:S000005940, Chr XVI... | n/a | <AUTHORS: meaning> |
| `Replicate 1` | number, 36 missing | 41788846.111194 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Replicate 2` | number, 36 missing | 42047682.9138028 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Replicate 3` | number, 36 missing | 41981748.0564184 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Replicate 1.1` | number, 36 missing | 12679889.1215347 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Replicate 2.1` | number, 36 missing | 12712938.6374153 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `Replicate 3.1` | number, 36 missing | 12759586.7761072 | <AUTHORS: unit> | <AUTHORS: meaning> |
| `SGDID` | text | S000005940 | n/a | <AUTHORS: meaning> |

Notes:

- `Accession`: protein identifier (e.g. `YPL019C`); `Description`: SGD description line;
  `SGDID`: SGD identifier.
- `Replicate 1`-`Replicate 3`: old-sample replicate values; `Replicate 1.1`-`Replicate 3.1`:
  young-sample replicate values. `<AUTHORS: what the values measure and in which unit, and
  what "control sample" refers to>`

## protein_abundances/SGD2Uniprot.pkl

Mapping table of 2,805 rows x 2 columns; notebook 2 merges it on `SGDID` to add `Uniprot`
to the abundance table and to the peptide table.

`statistical_association/data/protein_abundances/SGD2Uniprot.pkl`: 2,805 rows x 2 columns

| Column | Type | Example | Unit | Meaning |
| --- | --- | --- | --- | --- |
| `SGDID` | text | S000002468 | n/a | <AUTHORS: meaning> |
| `Uniprot` | text | Q12298 | n/a | <AUTHORS: meaning> |

Notes:

- `SGDID`: SGD identifier; `Uniprot`: UniProt accession.
  `<AUTHORS: where the mapping was obtained from and when>`
