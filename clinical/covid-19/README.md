# COVID-19 vaccination coverage by WHO region

[**Open the visual analysis**](story.ipynb) · 205 of 215 reporting areas had both region and first-dose coverage.

I compared the share of people who received at least one dose across reporting areas. I used each area once, so a small territory has the same weight as a large country.

## Results from the archived files

Of 215 vaccination records, 205 had both a region and a first-dose rate. I excluded 10 incomplete records from this comparison. Available update dates range from July 6, 2022 to December 31, 2023.

| WHO region | Areas | Mean per 100 | Median per 100 |
| --- | ---: | ---: | ---: |
| Africa | 45 | 43.78 | 45 |
| Americas | 45 | 68.47 | 69 |
| Eastern Mediterranean | 22 | 56.18 | 56 |
| Europe | 54 | 64.30 | 68.5 |
| South-East Asia | 10 | 80.80 | 78 |
| Western Pacific | 29 | 81.17 | 87 |

These figures describe reporting areas at different dates. Population-weighted coverage and vaccine effectiveness require different analyses.

## Reproduce the table

Run `python -m pip install pandas` and `python check.py` from this folder. The script also inventories 241 case records and 1,105 vaccine product records. Neither table contributes to the coverage denominator.

My [main notebook](covid_vaccination_analysis.ipynb) and [earlier exploration](practice.ipynb) document the original analysis. I cleared saved outputs and left the exploratory code in place. The main notebook attempts to plot vaccination coverage from a case table that lacks that field. I would need to align geographic identifiers and reporting dates before interpreting a comparison.

## Sources

[WHO COVID-19 dashboard](https://data.who.int/dashboards/covid19/about) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I preserved all three CSVs as archived. The product metadata identify 23 records from [Our World in Data](https://github.com/owid/covid-19-data/tree/master/public/data/vaccinations) (Mathieu et al., *A global database of COVID-19 vaccinations*). The summary above is my analysis.
