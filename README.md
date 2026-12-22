# Disability pension during emerging adulthood: survival analysis and machine learning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25020317.svg)](https://doi.org/10.5281/zenodo.25020317) [![tests](https://github.com/martingorosito/disability-pension-survival-ml/actions/workflows/tests.yml/badge.svg)](https://github.com/martingorosito/disability-pension-survival-ml/actions/workflows/tests.yml)

Code accompanying the paper:

> Gorosito, M. A., Berg, B., Yazidi, A., Hermansen, Å., Øiestad, B. E., Grotle, M., Richardsen, K. R.,
> & Haugerud, H. (2026). Disability pension during emerging adulthood: Insights from the Young-HUNT
> study on psychological distress, chronic pain, and policy reform. *International Journal of Medical
> Informatics*, 106216. https://doi.org/10.1016/j.ijmedinf.2025.106216

## About the paper

Disability pension (DP) among young adults has increased in Norway, with chronic pain and
psychological distress among the main causes. The paper uses two adolescent cohorts of the
Young-HUNT Study (1995–1997 and 2006–2008), linked to national registry data on DP, which represent
populations before and after the reform of the Norwegian Labour and Welfare Administration (NAV).

- **Associations**: crude and adjusted Cox models and Kaplan–Meier curves compare the risk of early
  DP between adolescents with chronic pain, psychological distress, their co-occurrence, or neither.
- **Prediction**: six survival models (CoxPH, CoxNet, Gradient Boosting, Random Survival Forest,
  Extra Survival Trees and DeepSurv) are developed and temporally validated by training on one
  cohort and validating on the other, and also developed within each cohort with all its predictors.
- **Risk factors**: SurvSHAP(t) and hazard ratios identify the predictors of early DP in each cohort.

**The results of the study are reported in the paper.** This repository contains the analysis
code only.

## Toy data and differences from the paper

The Young-HUNT and registry data cannot be shared. So that the code can be run,
`src/generate_toy_data.py` creates two synthetic cohorts with the same structure as the analysis
files (25 and 27 predictors, 22 of them common to both cohorts, a four-level exposure group and a
time-to-event outcome), but:

- variables have generic names (`NumVar_1`, `BinVar_1`, `OrdVar_1`, …) and generic codes;
- the exposure groups are labelled C1–C4 (C1 is the reference group), the cohorts `cohort1` and
  `cohort2`, and the outcome `Event` / `Time` (months);
- event times are simulated from a proportional hazards model with random effects.

**`results/` and `figures/` contain example outputs produced from the toy data (see the README in
each folder for the settings used); they do not match those in the paper.** Please refer to the
paper for the actual results.

Other differences from the analysis in the paper:

- The crude and adjusted Cox models by exposure group (Table 2) were fitted in Stata in the paper;
  here they are fitted in Python (lifelines). In the toy data the adjusted model uses two generic
  covariates in place of sex and parental education.
- The figure of DP recipients by calendar year (Fig. 1) is not included, since the toy data have no
  calendar dates; notebook 1 plots the cumulative incidence over follow-up instead.
- The hyperparameter grids in `settings/grid_settings.yml` are examples that contain the values
  used in the paper (`settings/models.yml`); the original grids and the DeepSurv grid search are not
  included.

## Repository structure

```
├── data/                   toy cohorts (generated, not tracked by git)
├── figures/                figures produced by the notebooks (examples from the toy data)
├── notebooks/
│   ├── 01_descriptives_km_cox.ipynb   events by exposure group, Kaplan-Meier curves, Cox models
│   ├── 02_grid_search.ipynb           hyperparameter search (5-fold cross-validation)
│   ├── 03_temporal_validation.ipynb   models developed on one cohort, validated on the other
│   ├── 04_full_models.ipynb           models developed within each cohort with all predictors
│   └── 05_explanations.ipynb          SurvSHAP(t) and hazard ratios
├── results/                tables produced by the notebooks (examples from the toy data)
├── settings/
│   ├── dtypes_common.yml   the 22 predictors common to both cohorts
│   ├── dtypes_cohort1.yml  all predictors of cohort 1
│   ├── dtypes_cohort2.yml  all predictors of cohort 2
│   ├── grid_settings.yml   hyperparameter grids
│   └── models.yml          model settings, evaluation times and explained models
├── src/
│   ├── generate_toy_data.py  synthetic cohorts
│   └── helpers.py            data preparation, DeepSurv wrapper, metrics and plots
├── requirements.txt
└── LICENSE
```

## How to run

Requires Python 3.8 or later.

```bash
python -m venv .venv
.venv\Scripts\activate             # Windows (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
python src/generate_toy_data.py    # writes data/cohort1.csv and data/cohort2.csv
jupyter notebook notebooks/
```

Run the notebooks in order. Notebook 2 is optional: notebooks 3–5 use the settings in
`settings/models.yml`. With the full settings (10 folds, large forests, DeepSurv), notebooks 3 and 4
take a while on a laptop CPU; lower `cv_folds` or `n_estimators` in `settings/models.yml` for a
quick run.

## License

MIT (see `LICENSE`).

## Citation

If you use this code, please cite the paper above.


The code itself is archived on Zenodo: [10.5281/zenodo.25020317](https://doi.org/10.5281/zenodo.25020317) (all versions).