import pandas as pd

print("Libraries imported successfully!")
annotation = pd.read_csv(
    "data/processed/gene_annotation.csv"
)

print(annotation.shape)
annotation.head()
print(annotation.columns)
import pandas as pd

print("Libraries imported successfully!")

de = pd.read_csv(
    "data/processed/differential_expression.csv"
)

annotation = pd.read_csv(
    "data/processed/gene_annotation.csv"
)

print(de.shape)
print(annotation.shape)
annotation = annotation[
    ["Tracking_ID", "HG19en82 Gene Name"]
]

print(annotation.head())
merged = pd.merge(
    de,
    annotation,
    on="Tracking_ID",
    how="left"
)

print(merged.head())
print(merged.shape)
merged.rename(
    columns={
        "HG19en82 Gene Name": "Gene_Name"
    },
    inplace=True
)

print(merged.head())
merged.to_csv(
    "data/processed/differential_expression_annotated.csv",
    index=False
)

print("Annotated differential expression saved successfully!")