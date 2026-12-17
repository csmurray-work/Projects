# Clinical survival analysis and computational coursework

I use this repository to bring together smaller analyses and coursework that don't need their own standalone project. One analysis I returned to was a historical lung cancer study: the two treatment groups had median survival times 51 days apart, but the full survival curves told a more complicated story. By day 180, the group with the shorter median had a slightly higher estimated probability of survival.

I used the [Veterans’ Administration lung cancer study](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/veteran.html), a historical randomized comparison of two regimens. My analysis is unadjusted and exploratory.

![Kaplan–Meier curves and participants at risk through day 360](survival.svg)

| Arm | Participants | Events | Censored | Median days | Day 90 survival | Day 180 survival |
|---|---:|---:|---:|---:|---:|---:|
| Standard | 69 | 64 | 5 | 103 | 54.7% | 21.2% |
| Test | 68 | 64 | 4 | 52 | 38.0% | 23.3% |

## Reading the curves

At day 180, only 13 participants in the standard arm and 14 in the test arm were still at risk immediately before that day’s events. I show the risk table because the tail of each curve depends on progressively fewer people.

The two-sided log-rank test over all follow-up gives **p = 0.928**. The median captures the first time estimated survival reaches 50%. The log-rank test combines differences over time, and differences in opposite directions can offset each other. This result does not establish equivalence.

## Reproduce the analysis

I used Python 3.12 and the public [Rdatasets mirror](https://vincentarelbundock.github.io/Rdatasets/). Run these commands from the project root in a virtual environment.

```sh
python -m pip install scipy==1.17.0
curl -fL https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/survival/veteran.csv -o veteran.csv
python survival_analysis.py veteran.csv
python plot_survival.py veteran.csv
```

[Analysis script](survival_analysis.py) · [Figure script](plot_survival.py) · [SAS comparison](https://github.com/csmurray-work/sas-clinical-trials)

I check the file digest before analysis. Status 1 indicates an event and 0 indicates right censoring. For tied times I keep people censored that day in the risk set when calculating that day’s events. I check a hand-calculated tie example and compare each estimate with SciPy. The figure stops at 360 days, while the test includes all follow-up.

I assume independent censoring within each arm. I would next examine baseline differences and estimate restricted mean survival with uncertainty over a justified common follow-up period.

## Related research

[Graduate research](https://github.com/csmurray-work/parkinsons-thesis) · [Protein networks](https://github.com/csmurray-work/PD-WPPINA) · [Transport model](https://github.com/csmurray-work/compartment-model-demo) · [Diabetes trial endpoints](https://github.com/csmurray-work/sas-clinical-trials/tree/main/studies/NCT03095651)

## Coursework and general analytics

| Project | Focus |
|---|---|
| [Bioinformatics databases](Access%20Bioinformatics%20Databases%20Using%20Biopython/) | Retrieving biological records with Biopython |
| [Breast cancer prediction](Breast%20Cancer%20Prediction%20Using%20Machine%20Learning/) | An educational classification exercise without clinical validation |
| [Financial reporting and analysis](Financial%20Reporting%20and%20Analysis/) | Organizing financial data for reporting |
| [Stock time series](coursework/stock-time-series) | Evaluate four historical indices using matched chronological holdouts |

[LinkedIn](https://www.linkedin.com/in/christophersmurray/) · [Tableau](https://public.tableau.com/app/profile/christopher.s.murray/vizzes) · [Kaggle](https://www.kaggle.com/chrismurraybiomath)
