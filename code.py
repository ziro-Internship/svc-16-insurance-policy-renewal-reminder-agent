
import pandas as pd

# Create synthetic insurance policy data
data = {
    "Policy_ID": ["P001", "P002", "P003", "P004", "P005"],
    "Customer_Name": [
        "Ravi Kumar",
        "Priya Sharma",
        "Arun Kumar",
        "Sneha Reddy",
        "Kiran Rao"
    ],
    "Policy_Type": [
        "Health", "Life", "Vehicle", "Health", "Life"
    ],
    "Premium_Amount": [15000, 25000, 12000, 18000, 30000],
    "Renewal_Status": [
        "Pending", "Renewed", "Pending", "Expired", "Pending"
    ],
    "Days_To_Expiry": [10, 0, 5, -15, 20]
}

# Convert data into DataFrame
df = pd.DataFrame(data)

# Save synthetic dataset
df.to_csv("insurance_synthetic_data.csv", index=False)

# Display first 5 records
print("\nINSURANCE SYNTHETIC DATA")
print(df.to_string(index=False))

# Dataset information
print("\nDATASET INFORMATION")
df.info()

# Dataset shape
print("\nDATASET SHAPE")
print(df.shape)

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

import pandas as pd

# Load synthetic insurance dataset
df = pd.read_csv("synthetic_data.csv")

# Display dataset in table format
print("\nINSURANCE DATASET")
print(df.head().to_string(index=False))

# Display dataset information
print("\nDATASET INFORMATION")
df.info()

# Display rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())