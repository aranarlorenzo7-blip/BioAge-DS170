# BioAge — DS 170 Final Project

**Project:** An Intelligent Morphometric-Based Age Estimation System for Selected *Scarus* Species Using K-Nearest Neighbors and Heuristic Feature Selection

**Proponent:** Rowench Ritchielle R. Canon  
**Course:** DS 170 — Introduction to AI

> Technical README draft for student review. Confirm the steps, independently understand and own the implementation, and document AI assistance before submission. This is not the final academic report.

## 1. Quick start (recommended: Google Colab)

1. Download or clone this repository and extract it if supplied as a ZIP.
2. Open [Google Colab](https://colab.research.google.com/), choose **File → Upload notebook**, and select `02_Notebook/BioAge_DS170_Final.ipynb`. An existing notebook is also available at [the project Colab link](https://colab.research.google.com/drive/1OhHE3plER-Kf1wQD2-mKmCezOcBUu-Ux), subject to Drive access. The repository copy is the signed 2 December 2026 notebook.
3. Connect to a **Python CPU runtime**. No GPU is necessary. The notebook uses NumPy, pandas, scikit-learn, Matplotlib and IPython. Colab provides `google.colab` for file upload and interactive callbacks.
4. Run cells from the beginning in order (**Runtime → Run all** or sequential execution). When Section 3.0 prompts for a dataset, upload `01_Data/BioAge_Final_399.csv` without renaming it. The notebook expects that file in the runtime's current working directory. If it already exists, verify that it is the correct version before running.
5. Allow Section 10.0 (repeated nested cross-validation) to finish before running the interpretation and deployment sections. For the interactive dashboard, run through Section 17.5 and then execute Section 17.6. If the runtime disconnects, rerun prerequisite cells. Section 17.7 is the fallback form.
6. Run Section 18.1–18.4 for automated application verification. Section 18.5 records prior local browser tests. Section 18.6 records the student’s 2 December 2026 self-attestation of eight live checks; Section 18.7 provides three synthetic demonstration queries and an audience-input check, still to be demonstrated. Do not treat saved outputs as proof of a new live run.

Generated CSV and PNG files are written to the runtime's working directory. Download them before disconnecting. Archived files in this repository are preserved; do not mix outputs from different runs when discussing execution time.

## 2. Reference dataset and inputs

`01_Data/BioAge_Final_399.csv` contains 399 screened reference specimens: 116 *S. dimidiatus*, 186 *S. niger*, and 97 *S. rivulatus*. The target is `Age_recorded` (years); the models are species-specific. See [`01_Data/Data_Dictionary.md`](01_Data/Data_Dictionary.md) for field definitions.

| Field | Measurement | Unit |
|---|---|---|
| SL_cm | Standard length | cm |
| TL_cm | Total length | cm |
| FW_g | Fish weight | g |
| OL_mm | Otolith length | mm |
| OW_mm | Otolith width | mm |
| OM_g | Otolith mass | g |

The species photographs are reference illustrations, not model inputs. Use the correct species and measurement units. The historical dataset and specimen photographs require permission review before public distribution; no open-data license is asserted.

## 3. Using the dashboard

Open **Section 17.6**. Choose the species, load a reference example or enter measurements, select a prediction method, and click **Estimate age**. Required fields depend on the selected method. Enter all six measurements to compare all applicable methods. Review the estimated age, selected features, neighbors, calculation, graphs and validation messages. Download the prediction CSV if needed.

A functional example is *S. rivulatus*, typical-age reference example, M5: expected estimate 4.00 years, k=3, SL and OL. This is a reference-set demonstration, not an independent test of accuracy. Neighbor ages are not a confidence or prediction interval.

## 4. Reproducing the evaluation

The original notebook is the source of truth. The fixed settings in Sections 8–10 are:

| Setting | Value |
|---|---|
| Random seed | 42 |
| Outer CV | 5 folds × 2 repeats per species |
| Inner CV | 3 folds |
| Candidate k | 3, 5, 7, 9 |
| GBFS search budget | 25 evaluated nonempty subsets |
| Exhaustive search | 63 nonempty subsets |
| Selection criterion | Inner-validation MAE |
| Methods | B0, M1, M2, M3, M4, M5 |

Method IDs: B0 = median baseline; M1 = body-only KNN; M2 = otolith-only KNN; M3 = all-feature KNN; M4 = KNN + exhaustive search; M5 = KNN + GBFS. Do not replace the held-out results with deployment-model predictions. Deployment in Section 17.1 uses the full eligible reference data.

To reproduce from scratch, run Phases I–XIII sequentially using the supplied dataset and unchanged notebook settings. Section 10.0 should generate 30 species-specific outer experiments, 180 method-fold evaluations and 4,788 held-out prediction rows (798 per method). Compare the newly generated `Final_Performance_Summary.csv` and `Final_Individual_Predictions.csv` against the archived files in `03_Results/`. Use `Final_Best_Methods_Corrected.csv` to retain ties. MAE, RMSE and bias are in years; R² is dimensionless. Small floating-point differences may occur; wall-clock search time depends on hardware, runtime and software.

### Optional: local headless reproduction

For the numerical and Python-side checks, the repository includes a thin execution utility that runs the notebook code in order without rewriting the model. It skips only the Colab-specific live dashboard rendering invocation, not the prediction callback definitions. It does not test the live browser connection.

From the extracted repository root, using Python 3.13.5 (the recorded environment):

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux; Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python tools/reproduce.py --output runs/reproduced
```

Choose a new output directory on each run. The utility refuses to overwrite an existing output directory. The pinned direct dependencies reflect the local reproduction environment; this is not a full transitive lockfile or a guarantee that every Colab runtime uses the same versions. The live HTML dashboard must be run in Colab.

### Recorded reproduction check (30 November 2026)

A fresh local headless execution completed all 40 code cells (excluding only the Colab-specific live dashboard invocation). All 4,788 held-out predictions, 180 fold metric rows, 18 pooled performance rows and 18 deployment configurations matched the archived values for the compared fields. All 45 engine and 54 application checks passed. See [`05_Verification/Reproduction_Audit_2026-11-30.json`](05_Verification/Reproduction_Audit_2026-11-30.json) and the associated run log. This check used an existing installed environment and the same execution approach as the portable helper, not a fresh dependency installation or a new live Colab test.

## 5. Repository map

| Path | Contents |
|---|---|
| `01_Data/` | Canonical screened dataset and data dictionary |
| `02_Notebook/` | Signed notebook, including saved outputs |
| `03_Results/` | Archived final comparison, biological and mathematical result CSVs |
| `04_Figures/` | Archived result and verification figures |
| `05_Verification/` | Deployment configurations, functional and robustness checks, verification evidence |
| `06_Documentation/` | Proposal and pending student-authored submission documents |
| `07_Presentation/` | Presentation preparation |
| `tools/reproduce.py` | Optional local execution helper |
| `requirements.txt` | Direct local Python dependencies |
| `SOURCE_MANIFEST.csv` | Provenance and SHA-256 hashes for staged and revised files |
| `REPOSITORY_INDEX.md` | Packaging audit and 2 December synchronization note |

## 6. Limitations and submission notes

See Sections 11, 15, 16 and 18 of the notebook for failure cases, diagnostics, validation scope and system limitations. The recorded ages are reference labels rather than newly verified chronological ages. Internal cross-validation is not external validation. The student’s Section 18.6 live sign-off has been recorded. Before submission, verify data and image permissions, obtain instructor clarification of the course authorship requirements, review the report and contribution log, and accurately disclose AI assistance, including coding, verification and repository organization. The 30 November reproduction audit refers to the original notebook at commit 5f45b31a1c4f090fefbc2d4f603368468a21839d; all 40 code-cell sources match the signed notebook, but this synchronization is not a fresh experimental run.

## 7. Sources

The original biological reference studies (Almario, 2019; Omalza, 2019; Mascariñas, 2024) and computational references are listed in the notebook's **References** section. Preserve their attribution when sharing any permitted project materials.
