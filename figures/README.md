# Figures

Figures written by the notebooks (PNG and SVG): cumulative incidence, Kaplan-Meier curves,
cumulative dynamic AUC over time, calibration plots, SurvSHAP(t) importance with hazard ratios, and
SurvSHAP(t) curves of single predictors (`survshap_variables/`).

The files in this folder are **example outputs from the toy data** (synthetic data from
`src/generate_toy_data.py`). They do not match the figures in the paper. For the actual
results see https://doi.org/10.1016/j.ijmedinf.2025.106216.

To keep the run time reasonable they were produced with lighter settings than those in this
repository (the code itself is unchanged), so the estimates are noisier:

- `settings/models.yml`: `cv_folds` 5 instead of 10; tree ensembles capped at 500 trees
- notebook 2: 3-fold instead of 5-fold cross-validation
- notebook 5: `N_EXPLAIN = 50` and `N_BOOTSTRAP = 200` (instead of 100 and 1000)

Running the notebooks overwrites these files.
