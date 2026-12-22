# Projects

I use these notebooks to show how I get from a research question to a result I can check. Each opens with a question, a chart and the analysis behind it. You can read the saved results directly on GitHub.

## Clinical research and modeling

| Notebook | Question or finding | Methods |
| --- | --- | --- |
| [Lung cancer survival](clinical/survival/story.ipynb) | Why did the medians differ by 51 days when the curves crossed? | SciPy, Kaplan–Meier |
| [SAS survival verification](clinical/sas-landmarks.ipynb) | All eight risk counts matched when I checked the saved SAS output with SQL. | SAS, SQL, Python |
| [Glucose model audit](clinical/qsp-type-2-diabetes/story.ipynb) | 7,638 saved glucose values fell below the intended model floor. | NumPy, pandas |
| [Parkinson’s drug transport](clinical/transport-rates.ipynb) | The largest rate ratios and largest absolute changes occurred on different routes. | Rate comparisons |
| [Regional vaccination coverage](clinical/covid-19/story.ipynb) | 205 of 215 reporting areas had both region and first-dose coverage. | SQLite, pandas |

[Pharmacokinetic model](https://github.com/csmurray-work/compartment-model-demo) · [Clinical trial programming in SAS](https://github.com/csmurray-work/sas-clinical-trials)

## Statistics, bioinformatics and business analysis

| Notebook | Question or finding | Methods |
| --- | --- | --- |
| [Breast cancer classification](Breast%20Cancer%20Prediction%20Using%20Machine%20Learning/story.ipynb) | A training-only pipeline missed four malignant cases on a fixed split. | scikit-learn |
| [PubMed search history](Access%20Bioinformatics%20Databases%20Using%20Biopython/story.ipynb) | Which of the 20 returned IDs did I follow up? | Biopython session audit |
| [Employee ratings](coursework/employee-ratings-r/story.ipynb) | The group with the highest share of top ratings had the smallest sample. | R, ggplot2, SciPy |
| [Turbine heat rates](coursework/turbine-heat-rate-r/story.ipynb) | How many engines would I need for a margin of 500? | R, Student’s t |
| [Financial statement reconciliation](Financial%20Reporting%20and%20Analysis/story.ipynb) | 38 values switched from negative to positive in matched line items. | openpyxl, pandas |
| [Stock index forecasts](coursework/stock-time-series/story.ipynb) | The prior close beat three moving averages on all four indices. | Rolling forecasts |

## Run the notebooks

I used Python 3.12. From the repository root, run

```sh
git submodule update --init --recursive
python -m pip install -r requirements-stories.txt jupyterlab
python -m jupyter lab
```

Open each notebook from its own directory and run the cells in order. For the survival notebooks, download [veteran.csv](https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/survival/veteran.csv) into [clinical/survival](clinical/survival/). For the forecast comparison, save [EuStockMarkets.csv](https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/EuStockMarkets.csv) as `coursework/stock-time-series/indices.csv`. Both analyses check the file digest.

All notebooks use Python kernels. The [SQL query](clinical/risk_sets.sql) runs inside the SAS comparison. The [SAS program](clinical/landmark_check.sas) and [R interval plot](coursework/employee-ratings-r/intervals.R) run separately. I checked the saved SAS estimates against Python and SQLite. The new SAS and R scripts still need native execution.

## Original work and source notes

- [COVID-19 vaccination coverage · WHO regional comparisons in Python](clinical/covid-19/)
- [Type 2 diabetes · Glucose, insulin and metformin simulations](clinical/qsp-type-2-diabetes/)
- [Parkinson’s disease · Four-compartment pharmacokinetic model](https://github.com/csmurray-work/compartment-model-demo)
- [Clinical trial programming · SAS and Python](https://github.com/csmurray-work/sas-clinical-trials)
- [Lung cancer survival analysis · Kaplan–Meier and log-rank testing](clinical/survival/)

- [Employee ratings and education · ANOVA in R](coursework/employee-ratings-r/)
- [Gas turbine heat rates · Statistical inference in R](coursework/turbine-heat-rate-r/)
- [Bioinformatics databases with Biopython](Access%20Bioinformatics%20Databases%20Using%20Biopython/)
- [Breast cancer classification](Breast%20Cancer%20Prediction%20Using%20Machine%20Learning/)
- [Financial reporting and analysis](Financial%20Reporting%20and%20Analysis/)
- [Stock market time series](coursework/stock-time-series/)
