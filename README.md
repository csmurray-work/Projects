# Projects and coursework

I use this repository for smaller analyses and course projects that helped me practice programming, statistics, and working with real datasets. Rather than giving every assignment its own repository, I'm keeping the work together and making it easier to find.

## Start here

| Area | Project | What I explored |
|---|---|---|
| Clinical statistics | [Survival analysis](#survival-analysis) | Kaplan–Meier curves, censoring, and treatment comparisons in the Veterans' Administration lung cancer study |
| Time-series methods | [Stock-index forecasting](coursework/stock-time-series/) | Whether trailing averages improve on a previous-close forecast |
| Bioinformatics | [Access bioinformatics databases](Access%20Bioinformatics%20Databases%20Using%20Biopython/) | Retrieving and working with biological records |
| Machine learning | [Breast cancer prediction](Breast%20Cancer%20Prediction%20Using%20Machine%20Learning/) | A coursework classification exercise, not a clinical prediction tool |
| Financial analytics | [Financial reporting](Financial%20Reporting%20and%20Analysis/) | Organizing and analyzing financial data |

These are different kinds of exercises, so I keep their data, methods, and limitations with each project instead of presenting them as one study.

## Survival analysis

I revisited the [Veterans' Administration lung cancer study](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/veteran.html) after noticing that the treatment groups had very different median survival times. Looking at the full Kaplan–Meier curves gave a more nuanced picture: the estimated curves cross, and the unadjusted log-rank comparison does not establish a difference between groups.

![Kaplan–Meier survival curves and risk table](survival.svg)

| Arm | Participants | Events | Median survival (days) | Survival at day 180 |
|---|---:|---:|---:|---:|
| Standard | 69 | 64 | 103 | 21.2% |
| Test | 68 | 64 | 52 | 23.3% |

The two-sided log-rank p-value is approximately 0.928. That is not evidence of equivalence, and the later portions of the curves rely on relatively few people remaining at risk. This is an exploratory, unadjusted analysis of a historical public dataset.

To reproduce it, download the [public CSV](https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/survival/veteran.csv), then run:

```bash
python -m pip install scipy==1.17.0
python survival_analysis.py veteran.csv
python plot_survival.py veteran.csv
```

The scripts check the input version and calculate the estimates. My [SAS comparison](https://github.com/csmurray-work/sas-clinical-trials) explores the same public survival dataset using a different programming environment; native SAS execution still needs verification.

## SAS and Python together

I can use SAS OnDemand for Academics and SAS Viya for Academics to run and compare the [clinical study programs](https://github.com/csmurray-work/sas-clinical-trials). I keep the SAS source and its environment instructions there rather than duplicating code in this coursework repository. This survival project remains the Python reference for comparing outputs across the tools; the native SAS runs still need to be verified.

## Reproducing the coursework

The stock-index benchmark has its own [instructions and tests](coursework/stock-time-series/README.md). Other coursework folders are preserved under their original names until I finish reviewing the original assignments and their source files. I don't want to rename an assignment or claim a result without confirming what the submitted work actually contained.

## Related research

My larger research projects live separately: [Parkinson's disease thesis](https://github.com/csmurray-work/parkinsons-thesis), [protein-network analysis](https://github.com/csmurray-work/PD-WPPINA), and [compartmental pharmacokinetics](https://github.com/csmurray-work/compartment-model-demo). Public clinical-study endpoint extraction is in [SAS clinical trials](https://github.com/csmurray-work/sas-clinical-trials/tree/main/studies/NCT03095651).

## Sources and attribution

The survival and stock-index analyses use public datasets credited in their project documentation. My original assignments and scripts remain distinct from third-party datasets, published research, and software packages. If I recover more coursework from earlier archives, I'll add it only after checking its provenance and whether it contributes something useful.
