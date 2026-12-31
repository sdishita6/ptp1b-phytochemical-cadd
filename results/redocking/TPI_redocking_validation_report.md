# PTP1B – TPI Redocking Validation

## Objective
To evaluate whether the AutoDock Vina docking workflow can reproduce
the experimentally observed binding pose of the reference ligand TPI
in the PTP1B crystal structure (PDB ID: 1BZC).

## Methodology
- Target: Human PTP1B
- Crystal structure: PDB 1BZC
- Reference ligand: TPI
- Docking software: AutoDock Vina 1.2.5
- Scoring function: Vina
- Exhaustiveness: 32
- Random seed: 20261231
- Number of requested modes: 10
- Search box: 22 × 22 × 22 Å
- Search centre: (-19.3938, 54.2731, 17.1499)

## Results

| Parameter | Result |
|---|---:|
| Best Vina score | -9.090 kcal/mol |
| Heavy atoms compared | 29 |
| Redocking RMSD | 1.544 Å |
| Reference benchmark | 2.0 Å |

## Interpretation
The redocked TPI pose showed an RMSD of 1.544 Å relative to
the crystal-bound reference pose. This is below the commonly used
2.0 Å pose-reproduction benchmark and supports reproduction of
the reference ligand pose in this particular PTP1B system.

The Vina score is a computational scoring estimate and should not
be interpreted as an experimentally measured binding affinity.

## Limitations
This validation evaluates one reference ligand in one protein
structure. It does not independently establish the reliability
of the docking protocol for every ligand or target.

## Associated Files
- TPI_redocking_validation.csv
- TPI_redocking.log
- TPI_redocked.pdbqt
- TPI_redocking_overlay.html
