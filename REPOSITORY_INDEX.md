# BioAge — repository organization (09.3)

The original 09.3 package organized existing project artifacts. The private repository was published, then synchronized on 2 December 2026 with the student-confirmed notebook. Archived evaluation artifacts and the historical reproduction audit remain unchanged.

## Canonical files
- `01_Data/BioAge_Final_399.csv`: 399 unique specimens; 116 S. dimidiatus, 186 S. niger, 97 S. rivulatus.
- `02_Notebook/BioAge_DS170_Final.ipynb`: exact bytes of the signed 2 December Drive notebook (94 cells, Phases I–XIII). Original Drive title: FINAL PROJECT_ DS170_Scarus_Age_Estimation.ipynb.
- `03_Results/Final_Performance_Summary.csv`: pooled held-out performance; `Final_Individual_Predictions.csv`: all 4,788 held-out prediction records. Other final CSVs contain fold metrics, selection, agreement and interpretation. The corrected best-method table is retained instead of the single-winner version because some methods tie.
- `04_Figures/`: saved final evaluation, interpretation and verification figures.
- `05_Verification/`: engine tests, robustness cases, deployment configurations and system/browser checks. The local browser checks used recorded responses. Section 18.6 contains the student’s self-attestation of 8/8 live checks; Section 18.7 demonstration queries remain separate.
- `06_Documentation/`: existing proposal and outstanding deliverables.
- `07_Presentation/`: preparation checklist.

## Reproduction notes for the student-written README
The notebook expects `BioAge_Final_399.csv` in its working directory; in Colab upload it from `01_Data` when prompted in Section 3.0. The notebook writes CSV/PNG outputs in its current working directory. The dashboard uses Google Colab callbacks, so plain Jupyter does not reproduce the entire live UI. The notebook contains preliminary demonstration sections, but their separate preliminary outputs and superseded notebooks are not included. The saved independent mechanical evaluation execution records Python 3.13.5, numpy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 and matplotlib 3.10.8. These are from the earlier verified evaluation, not a newly captured Colab environment; verify the environment and dependencies before writing a pinned requirements file.

## Provenance and limitations
The archived final-result files come from the prior verified 399-specimen run. Pooled MAE, RMSE, bias and R² agree with the latest notebook's saved results to four-decimal display precision. Wall-clock search times in the archived CSVs/figures differ from the latest Colab run; use a consistent run for any reported timing comparison and do not combine timings across runs. Full notebook rerun was not performed during this packaging step. Original thesis PDFs, obsolete notebooks, provisional data, synthetic preview images and duplicate CSVs are excluded. No original Drive files were moved or deleted.

Before submission, review data/photo distribution rights, course AI-use rules, and student authorship. The Git repository and README are present. Instructor clarification of the AI-assisted authorship requirements and permission to distribute historical materials remain unresolved.
