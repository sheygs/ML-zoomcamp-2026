# Module 04 — Evaluation Metrics for Classification

Homework solutions for **Module 4: Evaluation Metrics for Classification** of DataTalksClub's Machine Learning Zoomcamp 2026.

The goal of this assignment is to evaluate a binary classification model for predicting whether a lead converts using several model evaluation techniques.

## Homework focus

This assignment covers:

- using ROC AUC for numerical feature importance
- one-hot encoding categorical variables with `DictVectorizer`
- training logistic regression models
- evaluating model performance using ROC AUC
- calculating precision and recall across classification thresholds
- identifying the precision/recall intersection
- calculating and optimizing the F1 score
- using 5-fold cross-validation
- measuring variability across folds
- tuning logistic regression regularization with the `C` parameter

## Dataset

The homework uses the **2026 Lead Scoring dataset** from the official DataTalksClub repository.

The target variable is:

- `converted`

Missing categorical values are replaced with `NA`, and missing numerical values are replaced with `0.0`, following the homework instructions.

## Files

- `homework.ipynb` — completed Homework 4 solution

## Tools used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- `DictVectorizer`
- `LogisticRegression`
- `roc_auc_score`
- `precision_score`
- `recall_score`
- `f1_score`
- `KFold`
- `train_test_split`

## Official assignment

<https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/04-evaluation/homework.md>
