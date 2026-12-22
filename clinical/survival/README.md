# Lung Cancer Survival Analysis — Kaplan–Meier Curves and Log-Rank Testing in Python and SAS

[**Open the visual analysis**](story.ipynb) · Why did the medians differ by 51 days when the curves crossed?

**How can two groups have median survival times of 103 and 52 days, yet a log-rank p-value of 0.9277?** I used the [Veterans’ Administration lung cancer study](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/veteran.html) to see what each summary captures.

[Python analysis](survival_analysis.py) · [Plot code](plot_survival.py) · [SAS program](https://github.com/csmurray-work/sas-clinical-trials/blob/main/studies/lung-cancer-survival/04_survival.sas) · [Comparison tests](test_survival.py)

![Survival curves for standard and test arms with counts at risk through day 360](survival.svg)

## Reading the curves

I followed 69 people in the standard arm and 68 in the test arm. Each arm recorded 64 deaths. The remaining nine records were right-censored, so they contribute information until their last observed follow-up.

- **Day 52 and day 103.** The test arm reached 50% estimated survival on day 52. The standard arm reached that threshold on day 103. The 51-day gap describes those two points on the curves. It does not measure extra days of life for an individual.
- **Day 90.** Estimated survival was 54.7% in the standard arm and 38.0% in the test arm. There were 37 and 25 people still at risk just before that day.
- **Day 162.** The curves changed order. The standard estimate fell to 22.9%, below the test estimate of 24.9%.
- **Day 180.** The estimates were 21.2% and 23.3%. Only 13 and 14 people remained at risk, so individual events had more influence on the curves.
- **Day 365.** Beyond the plotted window, just four and six people remained at risk. I would be cautious about drawing conclusions from the tails.

## Why the median and log-rank test tell different stories

The median focuses on a single threshold. The log-rank test compares observed deaths with the counts expected at each event time across the full follow-up. When the direction of the difference changes, contributions from different periods can offset each other.

I obtained **p = 0.9277** for the two-sided, unadjusted comparison. This result does not establish that the treatments are equivalent. I would want to examine a prespecified follow-up window and uncertainty around the estimates before interpreting the size of any difference.

## How I checked the analysis

I calculated Kaplan–Meier survival by multiplying the conditional survival probabilities at successive event times. I counted participants at risk immediately before each day and included deaths on that day in the survival estimate. When a death and censoring share a day, both people enter the risk count.

I checked each step against SciPy’s survival function. In SAS OnDemand, I used PROC LIFETEST and exported [eight arm-by-day results](https://github.com/csmurray-work/sas-clinical-trials/blob/main/studies/lung-cancer-survival/results/ondemand/landmarks.csv). The tests compare all eight risk counts exactly and the probabilities within 0.000000001. They also cover tied times, an entirely censored sample and an unexpected input file.

## Reproduce the analysis

From the root of Projects, run the following in a Python environment with curl available. The plotting command regenerates the tracked SVG.

```bash
cd clinical/survival
python -m pip install scipy==1.17.0
curl -fL https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/survival/veteran.csv -o veteran.csv
curl -fL https://raw.githubusercontent.com/csmurray-work/sas-clinical-trials/main/studies/lung-cancer-survival/results/ondemand/landmarks.csv -o landmarks.csv
python survival_analysis.py veteran.csv
python plot_survival.py veteran.csv
python test_survival.py
```

I used the [Rdatasets mirror](https://vincentarelbundock.github.io/Rdatasets/) of the R survival package’s veteran dataset. The analysis checks the CSV digest before computing estimates. See the [SAS Studio instructions](https://github.com/csmurray-work/sas-clinical-trials/blob/main/docs/SAS-ENVIRONMENTS.md) to generate a fresh comparison file.
