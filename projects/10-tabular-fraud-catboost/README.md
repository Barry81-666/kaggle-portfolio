# Tabular Fraud Classification with CatBoost

This notebook uses CatBoost and stratified cross-validation for binary classification on private tabular data.

## Source

[Original Kaggle notebook](https://www.kaggle.com/code/handudu/tianchi-finance), version ID `116279535`.

## Preprocessing and Evaluation

The code fits an encoder on the combined training and test tables and computes validation AUC from hard class predictions.
