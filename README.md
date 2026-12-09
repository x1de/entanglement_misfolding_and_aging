# Native entanglement misfolding contributes to age-associated structural changes across the *Saccharomyces cerevisiae* proteome

This repository evaluates the association between native non-covalent lasso entanglements (NCLEs) and age-associated structural changes in the yeast proteome. It includes:

- Statistical association workflows (protein-level, residue-level, and association with abundance increase)
- Coarse-grained (CG) folding and misfolding simulation workflows
- Figure-generation notebooks
- A reproducible software environment (`bioenv.yml`)

## Design choices

This project does not use a formal workflow manager (for example, Snakemake or Nextflow) because:

- The analysis flow is linear.
- Major analysis steps are deterministic and notebook-based.
- The dataset is fixed and relatively small.
- Transparency and interactivity are priorities.

Given this scope, notebook-based orchestration was chosen for readability and accessibility.

## Primary entry points


| Workflow                | Location                   | Purpose                                                                                                                                      |
| ----------------------- | -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Statistical association | `statistical_association/` | Main notebooks for NCLE vs. structural-change association (odds ratios and residue-level analyses). See `statistical_association/README.md`. |
| CG simulations          | `cg_sims/`                 | Temperature-quenching workflows at 300 K, MSM analyses, and visualization. See `cg_sims/README.md`.                                          |


## Project layout

- `statistical_association/`: Association analyses, datasets, and notebooks
- `cg_sims/`: CG simulation inputs, scripts, and analysis workflows
- `bioenv.yml`: Conda environment specification

## Data overview

This project uses two primary input datasets for the association analyses.

### Input data


| Data              | Original source                                                                                   |
| ------------------|------------------------------------------------------------------------------------------------- |
| LiP-MS data       | [Molecular Cell dataset](https://linkinghub.elsevier.com/retrieve/pii/S1097276523006512)          |
| Entanglement data |  [JMB dataset](https://www.sciencedirect.com/science/article/abs/pii/S0022283624000251?via%3Dihub) |

### Terms of use for the upstream data

- LiP-MS data (Molecular Cell dataset): <AUTHORS: the terms or constraints on using this dataset, or "none apply">
- Entanglement data (JMB dataset): <AUTHORS: the terms or constraints on using this dataset, or "none apply">


### Processed data (used in notebooks)

The above inputs are integrated into single pickle file datasets: `statistical_association/data/SC_Ent.pkl`



## Installation

### Prerequisites

- [Conda/Miniconda](https://docs.conda.io/en/latest/miniconda.html)

All required packages are listed in `bioenv.yml`.

### Setup

1. Clone this repository and enter the project directory.
2. Create and activate the environment:

```bash
conda env create -f bioenv.yml
conda activate bioenv
```

## Reproducing results

### Statistical association

Notebook location: `statistical_association/notebook/`

Run the following notebooks:


| Notebook                                                   | Required input                                    |
| ---------------------------------------------------------- | ------------------------------------------------- |
| `1_0_SC_Ent_Protein_level.ipynb`                           | `statistical_association/data/SC_Ent.pkl`         |
| `1_1_SC_Ent_Residue_level.ipynb`                           | `statistical_association/data/SC_Ent.pkl`         |
| `2_Association_structural_change_abundance_increase.ipynb` | `statistical_association/data/protein_abundances` |


### CG simulations

Workflow location: `cg_sims/`

- Temperature quenching at 300 K: follow the workflow in `cg_sims/README.md`.

### Figures and tables

Main figures and Tables (results) are generated using following notebooks:

| Source                   | Notebook                                                                   | Output location                        |
| ------------------------ | -------------------------------------------------------------------------- | -------------------------------------- |
| Statistical association  | `1_0_Plot_Odd_at_protein_level.ipynb`, `1_1_Plot_Odd_at_residue_level.ipynb` | `statistical_association/notebook/`    |
| CG misfolding propensity | `Plot_misfolding_propensity_Nature_style.ipynb`                            | `cg_sims/plot_misfolding_probability/` |


## Computational requirements


| Component                                   | Storage                     | CPUs                                        | RAM   | GPUs     | Runtime                                                                                         |
| ------------------------------------------- | --------------------------- | ------------------------------------------- | ----- | -------- | ----------------------------------------------------------------------------------------------- |
| Statistical association (Jupyter notebooks) | Minimal                     | 1 core                                      | 8 GB  | None     | Negligible                                                                                      |
| CG simulations                              | Depends on trajectory count | 1 core (CPU-only) or 1 CPU + 1 GPU (faster) | 8 GB+ | Optional | ~3 h for short proteins (~100 residues, 1.5 us) to ~1 day for long proteins (~800 residues) |


Statistical association analyses run on modest hardware (for example, a laptop with 8 GB RAM and 1 CPU core). CG simulations can run on CPU only and benefit from optional GPU acceleration.

## Troubleshooting and known issues

- `statistical_association/notebook/1_1_SC_Ent_Residue_level.ipynb` prints pandas' `SettingWithCopyWarning` ("A value is trying to be set on a copy of a slice from a DataFrame") in the cell that adds the `length_z` column to `df`, which is a filtered slice of the full table (`df = df_all[df_all['entangled']==1]`). The warning is harmless for this notebook's results: the cell's stored output shows `df` carrying the new `length_z` column after the assignment, the residue-level table `df_residue_level` built from `df` in the two cells that follow holds the same `length_z` values and is the table the logistic regression fits on, and `df_all` is not referenced again after the filter, so no downstream step depends on whether the assignment reached it.
- `statistical_association/notebook/2_Association_structural_change_abundance_increase.ipynb` prints `RuntimeWarning: divide by zero encountered in log2` in the cell that computes `df['log2FC'] = np.log2(df['FC_norm'])`: `log2` is applied to zero values of `FC_norm`, for which it is undefined and NumPy returns `-inf`, and the `log2FC` column feeds the volcano plot (`plot_panel_a_volcano(df)`). <AUTHORS: check which entries hit the zero and whether the resulting log2 fold changes and the volcano plot are affected, and state here that the warning is harmless or what it changes>

## Authors

Quyen V. Vu<sup>1</sup>, Ian Sitarik<sup>2,3</sup>, Daniel A. Nissley<sup>2,3</sup>, and Edward P. O'Brien<sup>1,2,3,4</sup>*

1. Department of Chemistry, Pennsylvania State University, University Park, PA, USA
2. National Science Foundation - National Synthesis Center for the Emergence in the Molecular and Cellular Sciences, Pennsylvania State University, University Park, PA, USA
3. Institute for Computational and Data Sciences, Pennsylvania State University, University Park, PA, USA
4. Bioinformatics and Genomics Graduate Program, The Huck Institutes of the Life Sciences, Pennsylvania State University, University Park, PA, USA

*Scientific correspondence: [epo2@psu.edu](mailto:epo2@psu.edu)*

*Maintainer (code/data): [qzv5006@psu.edu](mailto:qzv5006@psu.edu) or [vuqv.phys@gmail.com*](mailto:vuqv.phys@gmail.com)

## License

This repository is licensed under the GNU General Public License v3.0 (GPL-3.0); see the [LICENSE](LICENSE) file for the full terms.

## How to cite

If you use these datasets in your work, please cite:

> <AUTHORS: full bibliographic reference when published (journal, volume, pages, year, DOI)>

This work was supported by the National Science Foundation (NSF) through the NSF National Synthesis Center for Emergence in the Molecular and Cellular Sciences (NCEMS) under Grant NSF MCB-2335029.