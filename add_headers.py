import pandas as pd

# Define column names for Boston Housing dataset
columns = ['CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 'AGE', 'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT', 'MEDV']

# Read the existing dataset (whitespace separated, no header)
try:
    df = pd.read_csv('dataset.csv', sep=r'\s+', header=None)
    
    # Assign new column names
    if len(df.columns) == len(columns):
        df.columns = columns
        # Save back to csv with standard comma separator and header
        df.to_csv('dataset.csv', index=False)
        print("Successfully added headers and converted to standard CSV.")
    else:
        print(f"Error: Column count mismatch. Expected {len(columns)}, got {len(df.columns)}")

except Exception as e:
    print(f"Error: {e}")
