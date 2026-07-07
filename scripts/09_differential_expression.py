import pandas as pd

print("Libraries imported successfully!")

# Load filtered expression matrix
expression = pd.read_csv(
    "data/processed/filtered_expression.csv"
)

# Load metadata
metadata = pd.read_csv(
    "data/metadata/sample_metadata.csv"
)

print("Expression matrix:")
print(expression.shape)

print("Metadata:")
print(metadata.shape)
young_samples = metadata[
    metadata["Experimental_Group"] == "Young"
]["Sample"].tolist()

print("Young samples:")
print(len(young_samples))
aged_samples = metadata[
    metadata["Experimental_Group"] == "Aged"
]["Sample"].tolist()

print("Aged samples:")
print(len(aged_samples))
young_expression = expression[
    ["Tracking_ID"] + young_samples
]

aged_expression = expression[
    ["Tracking_ID"] + aged_samples
]

print(young_expression.shape)
print(aged_expression.shape)
expression["Young_Mean"] = young_expression.iloc[:,1:].mean(axis=1)

expression["Aged_Mean"] = aged_expression.iloc[:,1:].mean(axis=1)

print(expression[
    ["Tracking_ID","Young_Mean","Aged_Mean"]
].head())
expression["Log2FC"] = (
    expression["Aged_Mean"] -
    expression["Young_Mean"]
)

print(expression[
    ["Tracking_ID","Log2FC"]
].head())
expression.to_csv(
    "data/processed/differential_expression.csv",
    index=False
)

print("Differential expression table saved!")