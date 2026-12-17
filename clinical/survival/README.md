# Survival analysis in Python

I revisited the [Veterans' Administration lung cancer study](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/veteran.html) after noticing that the treatment groups had very different median survival times. Looking at the full Kaplan–Meier curves gave a more nuanced picture: the estimated curves cross, and the unadjusted log-rank comparison does not establish a difference between groups.

![Kaplan–Meier survival curves and risk table](survival.svg)

| Arm | Participants | Events | Median survival (days) | Survival at day 180 |
|---|---:|---:|---:|---:|
| Standard | 69 | 64 | 103 | 21.2% |
| Test | 68 | 64 | 52 | 23.3% |

The two-sided log-rank p-value is approximately 0.928. That is not evidence of equivalence, and the later portions of the curves rely on relatively few people remaining at risk. This is an exploratory, unadjusted analysis of a historical public dataset.

## Reproduce the analysis

From `clinical/survival/`, download the [public CSV](https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/survival/veteran.csv), then run these commands.

```bash
python -m pip install scipy==1.17.0
python survival_analysis.py veteran.csv
python plot_survival.py veteran.csv
```

The scripts check the input version and calculate the estimates. My [SAS comparison](https://github.com/csmurray-work/sas-clinical-trials) explores the same public survival dataset using a different programming environment. In SAS OnDemand, I reproduced the log-rank p-value of 0.9277 and checked all eight arm-by-day results against Python.

