# Breast Cancer Diagnosis Prediction

A machine-learning project using the **Breast Cancer Wisconsin (Diagnostic)** dataset to classify observations as benign or malignant using Logisitic Regression.

## Project Question

**Can quantitative measurements from digitized breast-cell images distinguish benign from malignant diagnoses?**

## Approach

1. Audit and clean the dataset.
2. Examine the diagnosis distribution.
3. Separate the target and predictors.
4. Create a stratified 75/25 train/test split.
5. Standardize features without test-set leakage.
6. Train an interpretable logistic-regression baseline.
7. Evaluate accuracy, precision, recall, F1, ROC-AUC, and the confusion matrix.
8. Interpret the results and document limitations.

## Key Result

The original notebook run reported **93.7% accuracy** and **97.8% malignant recall** on 143 test observations.

The original preprocessing contained a test-set scaling issue, so those numbers are retained as historical results rather than presented as the final validated performance. The revised notebook fixes the preprocessing with a scikit-learn `Pipeline`.

## Conclusion

The dataset shows strong predictive signal for distinguishing benign and malignant observations with an interpretable baseline model.

This is a **machine-learning portfolio project, not a clinical diagnostic tool**. External validation, cross-validation, calibration, and model comparison would be needed before making stronger claims.

## Dataset

- UCI: https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic
- Kaggle: https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data

## Notebook

`breast_cancer_prediction_storyline.ipynb` presents the project as a narrative:

**Question → Data → Evidence → Model → Errors → Conclusion → Next Steps**

## Next Steps

- Repeated stratified cross-validation
- Compare Logistic Regression, SVM, Random Forest, and Gradient Boosting
- Analyze feature importance/coefficient stability
- Evaluate probability calibration and decision thresholds
- Test on independent data
