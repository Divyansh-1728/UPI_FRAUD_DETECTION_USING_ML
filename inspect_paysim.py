import pandas as pd

file_path = "dataset/paysim dataset.csv"

fraud_by_type = pd.DataFrame()

print("Analyzing fraud across transaction types...")

for chunk in pd.read_csv(file_path, chunksize=500000):

    result = pd.crosstab(
        chunk["type"],
        chunk["isFraud"]
    )

    fraud_by_type = fraud_by_type.add(
        result,
        fill_value=0
    )

print("\n========== FRAUD BY TRANSACTION TYPE ==========")

fraud_by_type = fraud_by_type.fillna(0).astype(int)

print(fraud_by_type)

print("\n========== FRAUD PERCENTAGE BY TYPE ==========")

fraud_percentage = (
    fraud_by_type[1] / fraud_by_type.sum(axis=1)
) * 100

print(fraud_percentage.round(4))

print("\n========== FRAUD FLAG DISTRIBUTION ==========")

flag_counts = pd.Series(dtype="int64")

for chunk in pd.read_csv(file_path, chunksize=500000):
    flag_counts = flag_counts.add(
        chunk["isFlaggedFraud"].value_counts(),
        fill_value=0
    )

print(flag_counts.astype(int))

print("\nAnalysis Completed!")