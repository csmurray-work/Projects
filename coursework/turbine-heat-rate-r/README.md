# Gas turbine heat rates and sample size planning

[**Open the visual analysis**](story.ipynb) · How many engines would I need for a margin of 500?

I reconstructed this exercise from my Statistical Methods R history and the HEATRATE column of GASTURBINE_Part.xlsx. My original session used a one-sided t-test and a sample size calculation. I added a check on the degrees of freedom when planning a new sample.

Run `Rscript analysis.R` from this folder. The [script](analysis.R) includes the sample size, mean and sample standard deviation, so the original course workbook is unnecessary.

## Does the mean exceed 10,000?

The 27 observations had a mean of 11,388.37 and a sample standard deviation of 1,278.29. Against the exercise benchmark of 10,000, the one-sided test gave t(26) = 5.644 and p = 0.0000031. The 99% lower confidence bound was approximately 10,779.

The calculation assumes independent observations and a sampling distribution appropriate for a t-test. The summary statistics alone cannot reveal outliers or establish how the engines were selected.

## How many observations would I plan for?

The original calculation used the 99th percentile of the t distribution. For a two-sided interval that corresponds to 98% confidence. Holding the original 26 degrees of freedom fixed and rounding up gives 41 observations for a margin of 500.

I recalculated the critical value at each candidate sample size. The smallest qualifying size was 39 at 98% confidence, compared with 28 at 95% and 48 at 99%. The script checks that one fewer observation misses the target. These are planning estimates based on the original variability.
