# Scientific Discussion

## 1. Molecular Docking Analysis

Four selected phytochemicals — Daidzein, Puerarin, Phloridzin and Vitexin — were evaluated against the catalytic active site of human Protein Tyrosine Phosphatase 1B (PTP1B) using AutoDock Vina.

The predicted docking scores were:

| Compound | Docking Score (kcal/mol) |
|---|---:|
| Daidzein | -8.275 |
| Puerarin | -7.827 |
| Phloridzin | -7.027 |
| Vitexin | -7.017 |

Daidzein produced the most negative docking score, followed by Puerarin. Phloridzin and Vitexin showed relatively similar scores.

These results indicate differences in predicted docking favourability within the selected binding-site model. However, docking scores alone cannot establish binding affinity, enzyme inhibition or therapeutic effectiveness.

## 2. Protein–Ligand Interaction Analysis

Computational protein–ligand interaction analysis identified different interaction patterns among the four compounds.

The recorded interactions included hydrogen bonds, hydrophobic contacts, pi-stacking and pi-cation interactions.

| Compound | Hydrogen Bonds | Hydrophobic | Pi-Stacking | Pi-Cation |
|---|---:|---:|---:|---:|
| Vitexin | 4 | 2 | 1 | 1 |
| Puerarin | 5 | 5 | 2 | 0 |
| Phloridzin | 4 | 6 | 0 | 0 |
| Daidzein | 4 | 5 | 2 | 0 |

Puerarin showed the highest recorded number of hydrogen bonds, while Phloridzin showed the highest number of hydrophobic interaction records.

Daidzein combined the most negative docking score with recorded hydrogen-bond, hydrophobic and pi-stacking interactions.

These observations provide a comparative description of the computational interaction records. They do not independently demonstrate stronger biological inhibition. The interaction records should also be reproducible from the corresponding docking poses and PLIP outputs.

## 3. ADMET Prediction Analysis

The four compounds were evaluated using the pkCSM platform to investigate predicted absorption, distribution, metabolism, excretion and toxicity-related properties.

### 3.1 Intestinal Absorption

| Compound | Predicted Intestinal Absorption |
|---|---:|
| Daidzein | 93.04% |
| Puerarin | 56.70% |
| Vitexin | 51.46% |
| Phloridzin | 23.99% |

Daidzein showed the highest predicted intestinal absorption, whereas Phloridzin showed the lowest.

### 3.2 Toxicity-Related Predictions

Puerarin showed positive predictions for hERG II inhibition and hepatotoxicity. Vitexin showed a positive hERG II inhibition prediction but a negative hepatotoxicity prediction.

Daidzein and Phloridzin showed negative predictions for these two endpoints.

Daidzein also showed positive predictions for CYP3A4 substrate status and inhibition of CYP1A2, CYP2C19, CYP2C9 and CYP3A4. These predictions may warrant further investigation of potential metabolic interactions.

All these observations are model-based predictions. They must not be interpreted as experimentally established toxicity, safety or drug-interaction outcomes.

## 4. Redocking Validation

The reference ligand TPI from the PTP1B crystal structure (PDB: 1BZC) was used for redocking assessment.

The best redocking score was -8.841 kcal/mol. The symmetry-corrected RMSD was 2.201 Å, slightly above the commonly used 2 Å pose-recovery heuristic.

A second docking run produced a score of -8.789 kcal/mol and a direct RMSD of 2.200 Å.

Although the docking scores were relatively consistent between runs, the reported visual overlap was partial. Therefore, the redocking assessment is considered preliminary rather than a definitive successful pose validation.

Further examination of ligand atom mapping, receptor preparation, grid placement and structural alignment is necessary.

## 5. Overall Interpretation

Among the four investigated compounds, Daidzein showed the most negative predicted docking score and the highest predicted intestinal absorption.

Puerarin showed the highest recorded hydrogen-bond count, while Phloridzin had the highest recorded hydrophobic interaction count.

These findings highlight differences in predicted binding-site interactions and computational ADMET profiles.

However, no single computational parameter is sufficient to identify a biologically effective PTP1B inhibitor. The combined results should be treated as preliminary candidates for further investigation rather than evidence of antidiabetic efficacy.

## 6. Study Limitations

- Molecular docking scores do not experimentally establish binding affinity or enzyme inhibition.
- TPI redocking produced a symmetry-corrected RMSD of 2.201 Å, slightly above the commonly used 2 Å heuristic.
- The reported interaction records require verification against the original docking poses and PLIP outputs.
- pkCSM results are computational predictions and require experimental validation.
- No experimental PTP1B enzyme inhibition assay was performed.
- No cellular or in-vivo evaluation was conducted.
- Further structural validation and independent computational studies are needed.

## 7. Future Scope

Future work may include:

- Improving and repeating reference-ligand redocking validation.
- Verifying protein–ligand interaction records using reproducible pose files.
- Molecular dynamics simulations to investigate complex stability.
- Additional binding-energy estimation and comparative analysis.
- Experimental PTP1B enzyme inhibition assays.
- Further investigation of promising compounds using appropriate biological models.

The present study provides a computational screening and comparative analysis framework for investigating selected phytochemicals against human PTP1B.
