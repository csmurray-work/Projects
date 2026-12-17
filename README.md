# Biostatistics and clinical research

## Why do the medians and the full survival curves tell different stories?

I use the [Veterans’ Administration lung cancer study](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/veteran.html) to practice working with censored outcomes. This historical randomized trial compares two treatment regimens. The question I use this example to answer is how much I would miss if I reported only the median.

![Kaplan–Meier curves and numbers at risk for the first 360 days](survival.svg)

| Arm | Participants | Events | Censored | Median days | Day 90 survival | Day 180 survival |
|---|---:|---:|---:|---:|---:|---:|
| Standard | 69 | 64 | 5 | 103 | 54.7% | 21.2% |
| Test | 68 | 64 | 4 | 52 | 38.0% | 23.3% |

The median difference is 51 days. By day 180 the ordering has reversed, with just 13 and 14 participants still at risk immediately before that day. The two-sided log-rank test over **all follow-up** gives p = 0.928. A median captures one crossing of the 50% line. The log-rank statistic combines observed and expected events across time, so differences in opposite directions can offset one another. This result does not establish equivalence.

### Reproduce the analysis

Use Python 3.12 in a fresh environment. The scripts read a local copy of the public [Rdatasets mirror](https://vincentarelbundock.github.io/Rdatasets/) of the R survival package dataset. They check its SHA-256 digest. This repo contains code and aggregate output only.

```sh
python -m pip install scipy==1.17.0
curl -fL https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/survival/veteran.csv -o veteran.csv
python survival_analysis.py veteran.csv
python plot_survival.py veteran.csv
```

[Analysis](survival_analysis.py) · [Figure code](plot_survival.py) · [SAS programming case studies](https://github.com/csmurray-work/sas-clinical-trials)

I treated status 1 as an event and 0 as right censoring. At tied times I included those censored that day in the risk set. The script checks a hand-calculated tie example and compares the product-limit estimate with SciPy at each recorded time. The graph stops at 360 days and omits censor marks for readability.

This unadjusted teaching analysis assumes independent censoring within arms. It does not assess baseline imbalances, establish a treatment recommendation or replace a prespecified analysis. I would next examine uncertainty in restricted mean survival over a justified common horizon.

## Other work

For my graduate work, start with the [Parkinson’s disease thesis companion](https://github.com/csmurray-work/parkinsons-thesis). The collections below separate research demonstrations from coursework and general analytics.

## Biological modeling and bioinformatics

- [Protein network coverage](https://github.com/csmurray-work/PD-WPPINA) compares a two-layer neighborhood with a synthetic SBML map. Run `python verify.py` to compare SQLite and Python across 1,001 score cutoffs.
- [Four-compartment transport](https://github.com/csmurray-work/compartment-model-demo) follows redistribution and elimination. A base R script summarizes the Python simulation.
- [Glucose and insulin feedback](https://github.com/csmurray-work/glucose-insulin-model) compares meal responses under two sensitivity settings using a one-minute time step.

## Coursework and general analytics

| Project | Focus |
|---|---|
| [Bioinformatics databases](Access%20Bioinformatics%20Databases%20Using%20Biopython/) | Retrieving biological records with Biopython |
| [Breast cancer prediction](Breast%20Cancer%20Prediction%20Using%20Machine%20Learning/) | An educational classification exercise without clinical validation |
| [Financial reporting and analysis](Financial%20Reporting%20and%20Analysis/) | Organizing financial data for reporting |
| [Stock time series](https://github.com/csmurray-work/stock-time-series) | Evaluate four historical indices using matched chronological holdouts |

[LinkedIn](https://www.linkedin.com/in/christophersmurray/) · [Tableau](https://public.tableau.com/app/profile/christopher.s.murray/vizzes) · [Kaggle](https://www.kaggle.com/chrismurraybiomath)
