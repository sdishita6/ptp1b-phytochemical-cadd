# PTP1B Phytochemical CADD Research

**A reproducible computational investigation of Indian medicinal plant-derived phytochemicals against human Protein Tyrosine Phosphatase 1B (PTP1B) for Type 2 Diabetes research.**

## Project Overview

Type 2 Diabetes Mellitus (T2DM) is a major metabolic disorder associated with insulin resistance and impaired glucose regulation.

Protein Tyrosine Phosphatase 1B (PTP1B), encoded by the *PTPN1* gene, negatively regulates insulin signalling and is an important target in antidiabetic drug-discovery research.

This project investigates four selected phytochemicals associated with *Prosopis cineraria* through a computer-aided drug design (CADD) workflow.

The study focuses on molecular docking, predicted protein–ligand interactions and computational ADMET evaluation.

## Research Objectives

- Investigate selected plant-derived phytochemicals against human PTP1B.
- Prepare the protein and ligand structures for molecular docking.
- Evaluate the docking protocol through reference-ligand redocking.
- Analyse predicted protein–ligand interactions.
- Compare computational ADMET predictions.
- Identify candidates for future experimental investigation.

## Research Target

| Parameter | Description |
|---|---|
| Disease | Type 2 Diabetes Mellitus |
| Protein target | Human PTP1B |
| Gene | PTPN1 |
| Protein structure | PDB: 1BZC |
| Protein chain | A |
| Reference ligand | TPI |
| Compound source | *Prosopis cineraria* |
| Research approach | Computer-Aided Drug Design |

## Selected Phytochemicals

1. Vitexin
2. Puerarin
3. Phloridzin
4. Daidzein

## Computational Workflow

1. Literature review and phytochemical selection
2. Protein structure retrieval from RCSB PDB
3. Ligand retrieval from PubChem
4. Protein and ligand preparation
5. Reference-ligand redocking validation
6. Active-site molecular docking using AutoDock Vina
7. Protein–ligand interaction analysis using PLIP
8. ADMET prediction using pkCSM
9. Comparative results analysis and documentation

## Preliminary Molecular Docking Results

| Compound | Best predicted docking score (kcal/mol) |
|---|---:|
| Daidzein | -8.275 |
| Puerarin | -7.827 |
| Phloridzin | -7.027 |
| Vitexin | -7.017 |

Daidzein produced the most negative predicted docking score among the four compounds.

These values are computational docking scores and should not be interpreted as experimentally measured binding affinities or inhibitory activities.

## Redocking Validation

The co-crystallised reference ligand TPI from PDB structure 1BZC was used to evaluate the docking protocol.

- Best docking score: -8.841 kcal/mol
- Symmetry-corrected RMSD: 2.201 Å
- Visual overlap: Partial
- Validation status: Preliminary; RMSD remained above the commonly used 2 Å heuristic.

Therefore, the docking protocol requires further optimisation and validation before stronger conclusions can be drawn.

## Protein–Ligand Interaction Analysis

Predicted interactions were analysed using PLIP.

The interaction categories included:

- Hydrogen bonds
- Hydrophobic interactions
- Pi-stacking interactions
- Pi-cation interactions

The interaction summary is available in `results/ptp1b_interaction_summary.csv`.

These are computationally identified interaction records, not experimentally confirmed molecular interactions.

## ADMET Prediction

The four compounds were evaluated using the pkCSM platform.

The analysis included predicted:

- Molecular and physicochemical properties
- Intestinal absorption
- Distribution-related properties
- CYP enzyme interactions
- Toxicity-related endpoints

Individual prediction reports and the comparative dataset are available in `results/admet/`.

All ADMET values are computational predictions and require experimental verification.

## Tools and Resources

| Tool / Database | Application |
|---|---|
| RCSB PDB | Protein structure retrieval |
| PubChem | Ligand structure retrieval |
| RDKit | Molecular processing and optimisation |
| Meeko | Protein and ligand preparation |
| AutoDock Vina | Molecular docking |
| PLIP | Protein–ligand interaction analysis |
| PyMOL | Molecular visualisation |
| pkCSM | ADMET prediction |
| SwissADME | Physicochemical and ADME analysis |
| Python | Data processing and analysis |

## Repository Structure

```text
ptp1b-phytochemical-cadd/
│
├── data/
│   ├── raw/
│   ├── metadata/
│   └── processed/
│
├── scripts/
├── results/
│   ├── admet/
│   ├── redocking_validation.csv
│   ├── ptp1b_interaction_summary.csv
│   └── ptp1b_integrated
