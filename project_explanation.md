# Project Explanation: Simple Linear Regression

Here is a simple, step-by-step explanation of what this project does.

## 1. The Goal
We want to predict **house prices** (`MEDV`) based on how many "lower status" people live in the area (`LSTAT`).
*   **Idea:** If there are more lower-status people, house prices usually go down. We want the computer to prove this and learn to predict prices.

## 2. The Steps We Took

### Step 1: Loading the Data
We gathered information about housing in Boston using a file called `dataset.csv`. This file has many columns, but we only care about two:
*   `LSTAT`: The feature we are looking at.
*   `MEDV`: The price we want to predict.

### Step 2: Cleaning the Data
Real-world data can be messy. Some rows might be empty. We used a command (`dropna()`) to remove any incomplete rows so our computer doesn't get confused.

### Step 3: Splitting the Data
Imagine studying for an exam. You don't want to see the exact questions on the exam before you take it, right?
*   **Training Set (80%):** We gave the computer 80% of the data to "study" and learn the patterns.
*   **Testing Set (20%):** We kept 20% hidden to test the computer later and see if it actually learned.

### Step 4: Training the Model
We used a method called **Linear Regression**.
*   The computer draws a straight line through the data points.
*   It tries to position the line so it is as close as possible to all the dots.
*   This line represents the "rule" for predicting prices.

### Step 5: Testing and Evaluating
We asked the computer to predict prices for the 20% hidden data.
*   **MSE (Mean Squared Error):** We checked how far off the predictions were from the real prices.
*   **R-squared:** We checked how well our "line" explains the price changes.

### Step 6: Visualizing
We created a picture (`regression_plot.png`).
*   **Blue Dots:** Real prices.
*   **Red Line:** The computer's prediction.
*   You can see the red line going down, confirming that as `LSTAT` goes up, prices go down.
