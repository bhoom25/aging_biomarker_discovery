import pandas as pd

print("Libraries imported successfully!")
# Load normalized data
expression = pd.read_csv("data/processed/normalized_expression.csv")

print("Normalized expression matrix loaded successfully!")
print(expression.shape)
gene_ids = expression["Tracking_ID"]

expression_values = expression.drop(columns=["Tracking_ID"])
filtered = expression_values[(expression_values > 1).sum(axis=1) >= 5]
filtered.insert(0, "Tracking_ID", gene_ids.loc[filtered.index])
print("\nFiltered expression matrix:")
print(filtered.head())

print("\nFiltered matrix shape:")
print(filtered.shape)
filtered.to_csv(
    "data/processed/filtered_expression.csv",
    index=False
)

print("\nFiltered expression matrix saved successfully!")