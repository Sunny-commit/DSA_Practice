#!/usr/bin/env python
# coding: utf-8

# --- Import Libraries ---
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns

# --- Load Dataset ---
df = pd.read_csv('weather.csv')

# Feature and Target Selection
X = df.iloc[:, 2].values
Y = df.iloc[:, 3].values

# --- Train-Test Split (80:20) ---
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.20, random_state=0)

# --- Train Linear Regression Model ---
X_train = X_train.reshape(-1, 1)
X_test = X_test.reshape(-1, 1)
regression = LinearRegression()
regression.fit(X_train, Y_train)
Y_pred = regression.predict(X_test)

# --- Evaluation Metrics ---
# MAE
mae = mean_absolute_error(y_true=Y_test, y_pred=Y_pred)
print("Mean Absolute Error (MAE):", mae)

# MSE
mse = mean_squared_error(y_true=Y_test, y_pred=Y_pred)
print("Mean Square Error (MSE):", mse)

# RMSE
rmse = mean_squared_error(y_true=Y_test, y_pred=Y_pred, squared=False)
print("Root Mean Square Error (RMSE):", rmse)




#!/usr/bin/env python
# coding: utf-8

# --- Classification Metrics Evaluation ---

# Confusion Matrix Components
TP = 10
TN = 12
FP = 1
FN = 2

# Metric Calculations
accuracy = (TP + TN) / (TP + TN + FP + FN)
precision = TP / (TP + FP)
recall = TP / (TP + FN)
f1_score = 2 * (precision * recall) / (precision + recall)
fpr = FP / (FP + TN)

# Print Results
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1_score)
print("False Positive Rate (FPR):", fpr)




#!/usr/bin/env python
# coding: utf-8

# --- Dataset Generation ---
from sklearn.datasets import make_classification
import pandas as pd
import numpy as np

X, y = make_classification(n_samples=50, n_features=5, n_informative=5,
                           n_redundant=0, n_classes=2, weights=[0.51, 0.49])

# --- K-Fold Split Function ---
def kfold_indices(data, k):
    fold_size = len(data) // k
    indices = np.arange(len(data))
    folds = []
    for i in range(k):
        test_indices = indices[i * fold_size : (i + 1) * fold_size]
        train_indices = np.concatenate([indices[:i * fold_size], indices[(i + 1) * fold_size:]])
        folds.append((train_indices, test_indices))
    return folds

# Define folds
k = 5
fold_indices = kfold_indices(X, k)
print("Example Fold (Train/Test indices):", fold_indices[0])

# --- Apply Logistic Regression on K-Folds ---
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

model = LogisticRegression()
scores = []

for train_idx, test_idx in fold_indices:
    X_train, y_train = X[train_idx], y[train_idx]
    X_test, y_test = X[test_idx], y[test_idx]
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    scores.append(accuracy_score(y_test, y_pred))

# Results
print("K-Fold Accuracy Scores:", scores)
print("Mean Accuracy:", np.mean(scores))





#!/usr/bin/env python
# coding: utf-8

# --- Imports ---
import pandas as pd
from sklearn.model_selection import KFold, cross_val_score
from sklearn.linear_model import LinearRegression
from numpy import mean, absolute, sqrt

# --- Create Dataset ---
df = pd.DataFrame({
    'y': [6, 8, 12, 14, 14, 15, 17, 22, 24, 23],
    'x1': [2, 5, 4, 3, 4, 6, 7, 5, 8, 9],
    'x2': [14, 12, 12, 13, 7, 8, 7, 4, 6, 5]
})

X = df[['x1', 'x2']]
y = df['y']

# --- K-Fold Cross-Validation ---
cv = KFold(n_splits=10, random_state=1, shuffle=True)
model = LinearRegression()

# MAE
mae_scores = cross_val_score(model, X, y, scoring='neg_mean_absolute_error', cv=cv, n_jobs=-1)
print("Mean Absolute Error (MAE):", mean(absolute(mae_scores)))

# RMSE
cv = KFold(n_splits=5, random_state=1, shuffle=True)
mse_scores = cross_val_score(model, X, y, scoring='neg_mean_squared_error', cv=cv, n_jobs=-1)
print("Root Mean Squared Error (RMSE):", sqrt(mean(absolute(mse_scores))))
