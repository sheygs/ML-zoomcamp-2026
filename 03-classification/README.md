# Module 03 — Machine Learning for Classification

Homework solutions for **Module 3: Machine Learning for Classification** of DataTalksClub's Machine Learning Zoomcamp 2026.

The goal of this assignment is to build and evaluate a classification model for predicting whether a lead converts, using the `converted` target variable.

## Homework focus

This assignment covers:

- checking and handling missing values
- identifying categorical and numerical features
- finding the mode of a categorical variable
- computing a correlation matrix for numerical features
- splitting data into training, validation, and test sets
- calculating mutual information for categorical variables
- one-hot encoding categorical features with `DictVectorizer`
- training logistic regression models
- evaluating models using accuracy
- feature elimination to identify less useful features
- testing different regularization strengths using the `C` parameter

## Dataset

The homework uses the **2026 Lead Scoring dataset** from the official DataTalksClub repository.

The target variable is:

- `converted`

The features include:

### Categorical features

- `lead_source`
- `industry`
- `employment_status`
- `location`

### Numerical features

- `annual_income`
- `number_of_courses_viewed`
- `interaction_count`
- `lead_score`

Missing categorical values are replaced with `NA`, while missing numerical values are replaced with `0.0`, following the homework instructions.

## Files

- `homework.ipynb` — completed Homework 3 solution

## Tools used

- Python
- NumPy
- Pandas
- Scikit-learn
- `train_test_split`
- `DictVectorizer`
- `LogisticRegression`
- `mutual_info_score`
- `accuracy_score`

## Official assignment

<https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/03-classification/homework.md>
