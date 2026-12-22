# Education and employee performance ratings

[**Open the visual analysis**](story.ipynb) · The group with the highest share of top ratings had the smallest sample.

For my 2023 Statistical Methods final project, I asked whether average performance ratings differed across five education groups. The first thing I noticed when revisiting the data was how narrow the rating scale was. All 1,470 records had a rating of either 3 or 4.

That makes the mean easy to interpret. A mean of 3.15 means that 15% of the group received a 4. The share ranged from 14.3% to 18.8%, and the group with the highest share was also the smallest, with 48 records.

## Reproduce the analysis

Run `Rscript analysis.R` from this folder. Only base R and the included [group counts](counts.csv) are needed. Sourcing [analysis.R](analysis.R) in an interactive R session also draws the group percentages and sample sizes.

My original one-way ANOVA gave F(4, 1465) = 0.623 and p = 0.646. I included Tukey comparisons to check the individual pairs. In this revision I added a contingency-table test (p = 0.6453) and a tie-corrected Kruskal–Wallis test (p = 0.6456). All three use the same observations. They provide little evidence of a difference in this dataset and cannot establish whether education affects job performance.

## Original adjusted models

My report cited [Employee Attrition and Factors on Kaggle](https://www.kaggle.com/datasets/thedevastator/employee-attrition-and-factors). I derived the counts from my archived HR_Analytics.csv. The script reconstructs only education and rating frequencies for the first analysis.

For the remaining models, place the matching HR_Analytics.csv beside the script. I used education and field of study as additive terms, then added job involvement, job satisfaction, hourly rate, prior employer count and total working years. I compared the full model with a version omitting education to check its contribution after adjustment (p = 0.689). The group counts alone cannot reproduce this step.
