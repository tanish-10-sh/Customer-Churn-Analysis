import pandas as pd
import numpy as np

# Load Dataset
df = pd.read_csv(
    r"Dataset\WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

# Display first 5 rows
print("FIRST 5 ROWS")
print(df.head())

# Display last 5 rows
print("\nLAST 5 ROWS")
print(df.tail())

# Dataset size
print("\nDATASET SHAPE")
print(df.shape)

# Column names
print("\nCOLUMN NAMES")
print(df.columns)

# Dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATES")
print(df.duplicated().sum())

# Numerical columns
numerical_columns = df.select_dtypes(
    include=["int64", "float64"]
)

print("Numerical Columns:")
print(numerical_columns.columns)

# Categorical columns
categorical_columns = df.select_dtypes(
    include=["object"]
)

print("\nCategorical Columns:")
print(categorical_columns.columns)

for column in df.columns:
    print(f"\nUnique values in '{column}':")
    print(df[column].value_counts())
    
print(df["Churn"].value_counts())
print(df["Contract"].value_counts())
print(df["PaymentMethod"].value_counts())

print(df.isnull().sum())

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],errors="coerce"
)

print(df["TotalCharges"].dtype)
print(df["TotalCharges"].isnull().sum())

# If missing value present fill with this code
# df["TotalCharges"] = df["TotalCharges"].fillna(0)

# Duplicate check if find then drop it 
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

# Customer ID check
print(df["customerID"].nunique())

# Cleaned dataset save or Tanish kandhowa
df.to_csv(
    r"Dataset\Cleaned_Customer_Data.csv",
    index=False
)
print("Cleaned dataset saved successfully.....")

