# PTP1B Phytochemical CADD Research

### Computational Screening of Selected Phytochemicals against Human Protein Tyrosine Phosphatase 1B for Type 2 Diabetes Research

**Research area:** Computational Biology | Computer-Aided Drug Design | Molecular Docking | Drug Discovery

---

## 1. Project Overview

Type 2 Diabetes Mellitus (T2DM) is a metabolic disorder associated with insulin resistance and impaired glucose regulation.

Protein Tyrosine Phosphatase 1B (PTP1B), encoded by the *PTPN1* gene, is a negative regulator of insulin signalling and an important molecular target in antidiabetic drug-discovery research.

This project investigates four selected phytochemicals in the context of Indian medicinal plant-derived compounds, with *Prosopis cineraria* as the botanical research context.

A computer-aided drug design (CADD) workflow was used to investigate their predicted interactions with human PTP1B and compare their computational ADMET profiles.

The study combines molecular docking, protein–ligand interaction analysis and in-silico ADMET prediction.

## 2. Research Objectives

- Investigate selected phytochemicals against human PTP1B.
- Retrieve and prepare protein and ligand structures.
- Evaluate the docking protocol using reference-ligand redocking.
- Compare predicted protein–ligand interaction patterns.
- Evaluate computational absorption, distribution, metabolism and toxicity-related properties.
- Identify compounds that warrant further structural and experimental investigation.

## 3. Research Target

| Parameter | Description |
|---|---|
| Disease context | Type 2 Diabetes Mellitus |
| Protein target | Human PTP1B |
| Gene | PTPN1 |
| Protein structure | PDB: 1BZC |
| Protein chain | A |
| Reference ligand | TPI |
| Botanical research context | *Prosopis cineraria* |
| Approach | Computer-Aided Drug Design |

## 4. Selected Phytochemicals

Four compounds were selected for comparative computational screening:

1. Vitexin
2. Puerarin
3. Phloridzin
4. Daidzein

Their molecular structures were retrieved from PubChem and included in the project dataset.

**Note:** The botanical occurrence and provenance of each compound should be supported by individual literature references; selection in this computational dataset alone does not establish their presence in the plant.

## 5. Computational Workflow

The study follows the following workflow:

1. Literature review and compound selection.
2. Retrieval of the human PTP1B structure from RCSB PDB.
3. Retrieval of phytochemical structures from PubChem.
4. Protein and ligand structure preparation.
5. Reference-ligand redocking assessment using TPI.
6. Molecular docking against the PTP1B catalytic active site.
7. Protein–ligand interaction analysis using PLIP.
8. ADMET prediction using pkCSM.
9. Comparative analysis and scientific documentation.

## 6. Molecular Docking Results

Molecular docking was performed using AutoDock Vina.

| Compound | Best Vina Score (kcal/mol) |
|---|---:|
| Daidzein | -8.275 |
| Puerarin | -7.827 |
| Phloridzin | -7.027 |
| Vitexin | -7.017 |

Daidzein produced the most negative predicted docking score, followed by Puerarin.

These scores indicate differences in predicted docking favourability under the computational protocol. They are not experimentally measured binding affinities and do not establish enzyme inhibition.

### Docking Score Comparison

![PTP1B Docking Score Comparison](figures/docking_score_comparison.png)

## 7. Reference-Ligand Redocking Validation

The co-crystallised reference ligand TPI from PDB structure 1BZC
was used to evaluate the pose-reproduction performance of the
AutoDock Vina docking workflow.

### Validation Parameters

| Parameter | Result |
|---|---:|
| Target | Human PTP1B |
| PDB structure | 1BZC |
| Reference ligand | TPI |
| Software | AutoDock Vina 1.2.5 |
| Scoring function | Vina |
| Exhaustiveness | 32 |
| Best Vina score | -9.090 kcal/mol |
| Heavy atoms compared | 29 |
| Direct redocking RMSD | 1.544 Å |
| Pose-reproduction benchmark | 2.0 Å |

### Interpretation

The redocked TPI pose showed a direct heavy-atom RMSD of 1.544 Å
relative to the crystal-bound reference coordinates. This is below
the commonly used 2.0 Å pose-reproduction benchmark.

The result supports reproduction of the reference ligand pose
within this particular PTP1B structure and docking setup.

The Vina score is a computational scoring estimate, not an
experimentally measured binding affinity.

### Structural Visualisation

An interactive 3D overlay of the crystal-bound and redocked TPI
poses is available here:

[View Interactive TPI Redocking Overlay](figures/TPI_redocking_overlay.html)

### Validation Files

Detailed parameters, results and computational records are available in:

- `results/redocking/TPI_redocking_validation.csv`
- `results/redocking/TPI_redocking_validation_report.md`
- `results/redocking/TPI_redocking.log`
- `results/redocking/TPI_redocked.pdbqt`

This assessment validates one reference ligand in one protein
structure. It does not establish the reliability of every ligand
docking result or experimental biological activity.

## 8. Protein–Ligand Interaction Analysis

Protein–ligand interaction records were analysed using PLIP.

The investigated interaction categories included:

- Hydrogen bonds
- Hydrophobic interactions
- Pi-stacking interactions
- Pi-cation interactions

The comparative records are summarised below.

| Compound | H-bonds | Hydrophobic | Pi-stacking | Pi-cation |
|---|---:|---:|---:|---:|
| Vitexin | 4 | 2 | 1 | 1 |
| Puerarin | 5 | 5 | 2 | 0 |
| Phloridzin | 4 | 6 | 0 | 0 |
| Daidzein | 4 | 5 | 2 | 0 |

Puerarin showed the highest recorded hydrogen-bond count, while Phloridzin showed the highest recorded hydrophobic interaction count.

### Interaction Comparison

![PTP1B Interaction Comparison](figures/interaction_comparison.png)

These values represent computational interaction records and are not experimentally confirmed molecular interactions. Reproducibility requires verification against the corresponding docking poses and PLIP output files.

## 9. ADMET Prediction

The four compounds were evaluated using the pkCSM platform.

The analysis included:

- Molecular and physicochemical properties
- Intestinal absorption
- Distribution-related properties
- CYP enzyme interactions
- Toxicity-related endpoints

### Predicted Intestinal Absorption

| Compound | Predicted Absorption |
|---|---:|
| Daidzein | 93.04% |
| Puerarin | 56.70% |
| Vitexin | 51.46% |
| Phloridzin | 23.99% |

Daidzein showed the highest predicted intestinal absorption among the four compounds.

### ADMET Comparison

![Predicted Intestinal Absorption](figures/admet_absorption_comparison.png)

Puerarin showed positive pkCSM predictions for hERG II inhibition and hepatotoxicity. Vitexin showed a positive hERG II inhibition prediction.

These are computational predictions, not experimentally established safety findings.

The comparative dataset and individual prediction reports are available in `results/admet/`.

## 10. Tools and Resources

| Tool / Database | Application |
|---|---|
| RCSB PDB | Protein structure retrieval |
| PubChem | Ligand structure retrieval |
| RDKit | Molecular processing |
| Meeko | Structure preparation for docking |
| AutoDock Vina | Molecular docking |
| PLIP | Protein–ligand interaction analysis |
| py3Dmol | Interactive molecular visualisation |
| pkCSM | ADMET prediction |
| SwissADME | Physicochemical and ADME analysis |
| Python | Data processing and visualisation |

## 11. Repository Structure

    ptp1b-phytochemical-cadd/
    ├── data/
    │   ├── raw/
    │   │   ├── protein/
    │   │   └── ligands/
    │   ├── metadata/
    │   └── processed/
    │       ├── ligand_input_copies/
    │       └── docked_poses/
    ├── docs/
    │   └── scientific_discussion.md
    ├── figures/
    │   ├── docking_score_comparison.png
    │   ├── interaction_comparison.png
    │   ├── admet_absorption_comparison.png
    │   └── TPI_redocking_overlay.html
    ├── references/
    ├── results/
    │   ├── admet/
    │   ├── redocking/
    │   ├── docking_scores.csv
    │   ├── ptp1b_interaction_summary.csv
    │   └── ptp1b_integrated_results_summary.csv
    ├── scripts/
    └── README.md

## 12. Study Limitations

- Docking scores do not establish experimental binding affinity or enzyme inhibition.
- Reference-ligand redocking validation was performed using one reference ligand and one protein structure; broader validation is still required.
- Interaction records require verification against original docking poses and PLIP outputs.
- ADMET results are computational predictions.
- No experimental PTP1B enzyme inhibition assay was performed.
- No cellular or in-vivo validation was conducted.

## 13. Future Scope

Future investigations may include:

- Improved reference-ligand redocking validation.
- Verification of protein–ligand interaction records.
- Molecular dynamics simulations.
- Additional binding-energy analysis.
- Experimental PTP1B enzyme inhibition assays.
- Further biological evaluation of promising compounds.

## 14. Research Significance

This project demonstrates an integrated computational workflow for comparative screening of selected phytochemicals against human PTP1B.

It combines molecular structure processing, molecular docking, predicted protein–ligand interaction analysis and computational ADMET evaluation to establish a starting point for further drug-discovery investigation.

**All findings are computational and hypothesis-generating; experimental studies are required to establish biological activity and safety.**
