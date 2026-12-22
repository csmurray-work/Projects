# Breast cancer classification coursework

[**Open the visual analysis**](story.ipynb) · A training-only pipeline missed four malignant cases on a fixed split.

This archived exercise uses the [Breast Cancer Wisconsin (Diagnostic) dataset](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic) to explore a logistic-regression classifier. It is not a clinical diagnostic tool.

## What the notebook contains

The [original notebook](breast_cancer_prediction.ipynb) loads 569 observations, drops a column with missing values while retaining all 569 rows, and uses a 75/25 train/test split. The historical notebook is preserved as written; it expects a local dataset file.

## What the saved results mean

The saved predictions match 134 of 143 test labels (93.7% accuracy) and capture 45 of 46 malignant labels (97.8% malignant recall). These describe one historical run only. The split was not stratified or seeded, and the scaler was fitted separately to the test features. That uses information from the test set and makes the reported performance unsuitable as a validated estimate.

In the new analysis I use a seeded, stratified split and fit the scaler and logistic regression together on training data. The archived predictions remain unchanged.
