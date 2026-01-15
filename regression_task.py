import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load the dataset
try:
    df = pd.read_csv('dataset.csv')
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: dataset.csv not found.")
    exit()

# Display first few rows
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# Data Cleaning: Drop rows with missing values
df = df.dropna()

print("\nColumns:", df.columns)

# Select features for Simple Linear Regression
# Target: MEDV (Median value of owner-occupied homes in $1000s)
# Feature: LSTAT (% lower status of the population)
target_col = 'MEDV'
feature_col = 'LSTAT'

print(f"\nSelected Feature: {feature_col}")
print(f"Selected Target: {target_col}")

if feature_col not in df.columns or target_col not in df.columns:
    print(f"Error: Columns {feature_col} or {target_col} not found in dataset.")
    exit()

X = df[[feature_col]]
y = df[target_col]

# Splitting the dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Training the model
model = LinearRegression()
model.fit(X_train, y_train)

# Making predictions
y_pred = model.predict(X_test)

# Evaluation
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"\n--- Model Evaluation ---")
print(f"Coefficients: {model.coef_[0]}")
print(f"Intercept: {model.intercept_}")
print(f"Mean Squared Error: {mse}")
print(f"R-squared: {r2}")

# Visualization
plt.figure(figsize=(10, 6))
plt.scatter(X_test, y_test, color='blue', label='Actual')
plt.plot(X_test, y_pred, color='red', linewidth=2, label='Predicted')
plt.xlabel(f"{feature_col} (% Lower Status)")
plt.ylabel(f"{target_col} (Price $1000s)")
plt.title(f'Linear Regression: {target_col} vs {feature_col}')
plt.legend()
plt.savefig('regression_plot.png')
print("\nPlot saved as 'regression_plot.png'")
