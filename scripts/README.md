
# Project Analysis Scripts

This directory contains Python scripts used for file validation and docking-score analysis in the PTP1B phytochemical CADD project.

## 1. validate_project_files.py

- Checks the four ligand SDF files in raw and processed directories.
- Uses SHA-256 checksums to verify file integrity.
- Confirms whether processed copies are identical to original inputs.

## 2. analyze_docking_scores.py

- Reads results from `results/docking_scores.csv`.
- Ranks compounds by their best Vina docking scores.
- Generates a 300-DPI docking-score comparison plot.
- Saves the plot as `figures/docking_score_comparison_reproduced.png`.

## Requirements

- Python 3
- pandas
- matplotlib

## Run the scripts

From the project root:

```bash
python scripts/validate_project_files.py
python scripts/analyze_docking_scores.py
