# Financial reporting coursework

[**Open the visual analysis**](story.ipynb) · 38 values switched from negative to positive in matched line items.

This archived project reshapes an income statement export into a table for a Tableau dashboard. The [original cleaning notebook](Income-Statement-Cleaning-Jupyter%20Notebook.ipynb) transposes the workbook to one row per fiscal year. Its saved output has five rows (2021–2025) and 23 columns.

## Limits of the archived workbook and dashboard

- The code removes five source rows by position, drops source and blank rows from the data block, and selects fiscal years 2021–2025.
- Values are coerced to numbers, with unparseable entries becoming missing, and converted to absolute values. The resulting data do not preserve negative signs and should not be used for sign-sensitive analysis.
- The two sample checks in the notebook are spot checks, not a full reconciliation of the workbook or dashboard against company filings. No corrected workbook or dashboard is provided here.

For a production version, select line items by label, preserve signs and missing values, and reconcile outputs to the original company filings before publishing financial conclusions.
