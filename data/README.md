# Data

The study data (Young-HUNT linked to registry data) cannot be shared and are not included in this
repository.

Create the synthetic cohorts used by the notebooks from the repository root:

```bash
python src/generate_toy_data.py
```

This writes `data/cohort1.csv` (25 predictors) and `data/cohort2.csv` (27 predictors):
semicolon-separated, one row per (artificial) participant, with predictors with generic names (see
`settings/dtypes_*.yml`), the exposure group `CatVar_1` (1–4, labelled C1–C4), the event indicator
`Event` (1 = event, 0 = censored) and the follow-up time `Time` in months. The toy data are random
and say nothing about the study population.
