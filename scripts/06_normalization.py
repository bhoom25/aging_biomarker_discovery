import pandas as pd
import numpy as np

# Load expression matrix
expression = pd.read_csv("data/processed/expression_matrix.csv")

print("Expression matrix loaded successfully!")
gene_ids = expression["Tracking_ID"]

expression_values = expression.drop(columns=["Tracking_ID"])
normalized = np.log2(expression_values + 1)

print("Normalization completed!")
normalized.insert(0, "Tracking_ID", gene_ids)
print("\nFirst five rows:")

print(normalized.head())
normalized.to_csv(
    "data/processed/normalized_expression.csv",
    index=False
)

print("\nNormalized expression matrix saved successfully!")