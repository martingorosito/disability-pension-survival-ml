"""Generate synthetic (toy) cohorts to run the code without the original study data.

The study data cannot be shared. This script creates two artificial cohorts with the same
*structure* as the analysis files, but with generic variable names, generic codes and randomly
chosen associations:

- Cohort 1: 25 predictors; Cohort 2: 27 predictors. 22 predictors are common to both cohorts
  (used for temporal validation); the others exist in one cohort only.
- `CatVar_1` is a four-level exposure group (1-4, labelled C1-C4; C1 is the reference group).
- Outcome: time to event in months (`Time`) and event indicator (`Event`, 1 = event, 0 = censored).
  Event times follow a proportional hazards model with a Weibull baseline hazard; the linear
  predictor combines the exposure group and randomly weighted predictors. Follow-up ends at an
  administrative censoring time or at random drop-out.
- The two cohorts share the predictor definitions but differ slightly in their distributions,
  effects and event rates, so that temporal validation has some drift to detect.

Nothing in these data reflects the original variables, their coding or the study population, and
results obtained with them will not match the paper.

Usage (from the repository root):
    python src/generate_toy_data.py                 # 5000 rows per cohort -> data/cohort1.csv, data/cohort2.csv
    python src/generate_toy_data.py --n 8000 --seed 1
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

COMMON = ([f'NumVar_{i}' for i in range(1, 5)] + [f'BinVar_{i}' for i in range(1, 6)]
          + [f'OrdVar_{i}' for i in range(1, 13)] + ['CatVar_1'])
ONLY = {1: ['BinVar_6', 'OrdVar_13', 'OrdVar_14'],
        2: ['NumVar_5', 'OrdVar_15', 'OrdVar_16', 'OrdVar_17', 'OrdVar_18']}

GROUP_PROBS = [0.55, 0.20, 0.08, 0.17]                     # exposure groups C1-C4
COHORTS = {  # event rate, administrative follow-up range (months), exposure log-hazard ratios C2-C4
    1: dict(event_rate=0.02, follow_up=(140, 170), group_effects=[0.10, 0.15, 0.20]),
    2: dict(event_rate=0.035, follow_up=(120, 175), group_effects=[0.30, 0.45, 0.80]),
}
MISSING_RATE = 0.02


def _feature_spec(rng):
    """Shared definition of every predictor (type, distribution and loadings on two latent factors)."""
    names = sorted(set(COMMON) | set(ONLY[1]) | set(ONLY[2]) - {'CatVar_1'})
    spec = {}
    for name in names:
        if name.startswith('NumVar'):
            s = dict(kind='num', scale=rng.uniform(1, 10), loc=rng.uniform(5, 40))
        elif name.startswith('BinVar'):
            s = dict(kind='bin', prevalence=rng.uniform(0.1, 0.5))
        else:
            n_levels = int(rng.integers(3, 6))
            s = dict(kind='ord', probs=rng.dirichlet(np.full(n_levels, 3.0)))
        s['loadings'] = rng.uniform(-0.45, 0.45, size=2)
        s['beta'] = rng.normal(0, 0.3) if rng.random() < 0.6 else 0.0    # effect on the hazard
        spec[name] = s
    return spec


def _cohort(cohort, n, spec, rng):
    cfg = COHORTS[cohort]
    group = rng.choice(4, size=n, p=GROUP_PROBS)
    factor_a = np.isin(group, [1, 3]) + rng.standard_normal(n)
    factor_b = np.isin(group, [2, 3]) + rng.standard_normal(n)
    latent = np.column_stack([factor_a, factor_b]).astype(float)
    latent = (latent - latent.mean(axis=0)) / latent.std(axis=0)

    data, lp = {}, np.zeros(n)
    for name in [c for c in COMMON if c != 'CatVar_1'] + ONLY[cohort]:
        s = spec[name]
        a, b = s['loadings']
        score = latent @ s['loadings'] + np.sqrt(1 - a**2 - b**2) * rng.standard_normal(n)
        score = score + rng.normal(0, 0.1)                                # small cohort-specific shift
        if s['kind'] == 'num':
            values = (s['loc'] + s['scale'] * score).round(1)
        elif s['kind'] == 'ord':
            values = np.searchsorted(np.quantile(score, np.cumsum(s['probs'])[:-1]), score).astype(float)
        else:
            values = (score > np.quantile(score, 1 - s['prevalence'])).astype(float)
        data[name] = values
        lp += s['beta'] * rng.uniform(0.8, 1.2) * (values - values.mean()) / (values.std() + 1e-9)
    data['CatVar_1'] = group + 1
    lp += np.r_[0, cfg['group_effects']][group]

    # Event times: Weibull baseline hazard, scale tuned to reach the target event rate
    shape = 1.3
    follow_up = rng.uniform(*cfg['follow_up'], size=n)
    dropout = rng.exponential(2000, size=n)
    u = rng.random(n)
    lo, hi = 1e-12, 1.0
    for _ in range(100):
        lam = np.sqrt(lo * hi)
        t_event = (-np.log(u) / (lam * np.exp(lp))) ** (1 / shape)
        rate = np.mean(t_event <= np.minimum(follow_up, dropout))
        lo, hi = (lam, hi) if rate < cfg['event_rate'] else (lo, lam)
    censor = np.minimum(follow_up, dropout)

    df = pd.DataFrame(data)
    for col in df.columns:
        if col != 'CatVar_1':
            df.loc[rng.random(n) < MISSING_RATE, col] = np.nan
    df['Event'] = (t_event <= censor).astype(int)
    df['Time'] = np.maximum(1, np.ceil(np.minimum(t_event, censor))).astype(int)
    return df


def generate(n=5000, seed=0):
    rng = np.random.default_rng(seed)
    spec = _feature_spec(rng)
    return {c: _cohort(c, n, spec, rng) for c in COHORTS}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--n', type=int, default=5000, help='rows per cohort (default 5000)')
    parser.add_argument('--seed', type=int, default=0, help='random seed (default 0)')
    parser.add_argument('--out', default=str(ROOT / 'data'), help='output folder')
    args = parser.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for cohort, df in generate(args.n, args.seed).items():
        path = out / f'cohort{cohort}.csv'
        df.to_csv(path, sep=';', index=False)
        print(f'Cohort {cohort}: {len(df)} rows, {df.shape[1] - 2} predictors, '
              f'{df["Event"].mean():.1%} events, max follow-up {df["Time"].max()} months -> {path}')


if __name__ == '__main__':
    main()
