# Explainable machine learning for computational problem-solving (PISA 2025)

MSc thesis, Business Analytics, Católica Lisbon School of Business and Economics.
**Thesis:** *Predicting Computational Problem-Solving: An Explainable Machine Learning Analysis of PISA 2025 in the EU*
(Lorena Sorrentino, 4 January 2027).

Which student-, school- and system-level characteristics predict computational problem-solving (CPS) performance
of 15-year-olds in 24 EU countries? The analysis uses the PISA 2025 "Learning in the Digital World" (LDW) assessment,
compares OLS, random forest and XGBoost on unseen schools, describes the variance by level with a multilevel model and GPBoost, and explains the best model with SHAP values.

## Data
- **PISA 2025 public-use files** (SPSS format), freely available from the OECD:
  https://www.oecd.org/en/data/datasets/pisa-2025-database.html
  They are **not** included here. Place them in `data/raw/` with the following structure (as specified in `config.py`):
  - `data/raw/CY09_MS_STU_PUF/CY09_MS_STU_PUF.sav` (student file)
  - `data/raw/CY09_MS_SCH_PUF/CY09_MS_SCH_PUF.sav` (school file)
  - `data/raw/CY09_MS_LDW_PUF/CY09_MS_LDW_20260806.sav` (LDW item file)
- **Eurostat** system-level indicators (source: Eurostat; datasets `prc_ppp_ind_1`, `gov_10a_exp`, `isoc_cbs`,
  `isoc_sks_itspt` plus `nama_10_pc` and `tepsr_sp410`, which were checked and excluded in notebook 03b): the downloaded files are included in `data/external/` (source links in notebook 03b).
  Eurostat revises its data; the included files are the version used in the thesis.

## Notebooks (run in this order)
| Notebook | Content |
|---|---|
| `01_BuildTargetSample` | EU-26 students who actually took the LDW assessment (Cyprus is not in the public-use files) |
| `02_ExploreOutcome` | Distribution of CPS, plausible values, weights |
| `03a_PISA_PredictorAudit` | Audit and selection of student- and school-level predictors |
| `03b_ExternalData_PredictorAudit` | Eurostat system-level indicators |
| `04_BuildAnalysisDataset` | EU-24 analysis sample (Luxembourg and Malta excluded: school IDs suppressed), recoding, missing-value flags, weights, train/test split |
| `05_EDA` | Descriptive statistics |
| `06_LinearModels` | Variance decomposition, OLS baseline, progressive blocks, multilevel model |
| `07_TreeModels` | Tuning and final fits of random forest, XGBoost and GPBoost; test evaluation of random forest and XGBoost; GPBoost variance by level; predictive power per level |
| `08_SHAP` | SHAP values of XGBoost: importance per predictor, level and group; direction; missing values |
| `09_Robustness` | Robustness checks: country dummies vs. system indicators, GPBoost vs. XGBoost, student vs. senate weights, weighted vs. unweighted OLS |

Each notebook lists its inputs, outputs and key decisions at the top. Results are written to `results/tables/`
and `results/figures/`; student-level intermediate files to `data/processed/` (not uploaded).

## Run time and reproducibility
- The multilevel models in `06_LinearModels` take several minutes per plausible value (about 50 minutes for all ten).
- Tuning in `07_TreeModels` and the SHAP computations in `08_SHAP` and `09_Robustness` also take a while; saved
  results are loaded if they exist (delete them to recompute).
- All random processes use a fixed seed (42). GPBoost is not fully reproducible across runs; the differences to the
  saved predictions are printed in `09_Robustness`.

## Setup
Python 3.14. Install the packages with `pip install -r requirements.txt`.