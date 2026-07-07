import pandas as pd

print("Libraries imported successfully!")

# Load significant genes
significant = pd.read_csv(
    "results/significant_genes.csv"
)

print("Significant genes loaded!")
print(significant.shape)

# Load gene annotation
annotation = pd.read_csv(
    "data/processed/gene_annotation.csv"
)

print("Gene annotation loaded!")
print(annotation.shape)

# Keep only required columns
annotation = annotation[
    ["Tracking_ID", "HG19en82 Gene Name"]
]

annotation.columns = [
    "Tracking_ID",
    "Gene_Name"
]

# Merge
merged = significant.merge(
    annotation,
    on="Tracking_ID",
    how="left"
)

print("\nMerged dataset:")
print(merged.shape)

print("\nFirst 5 rows")
print(merged.head())

# Remove genes without names
genes = (
    merged["Gene_Name"]
    .dropna()
    .drop_duplicates()
)

print("\nNumber of unique gene symbols:")
print(len(genes))

# Save merged table
merged.to_csv(
    "enrichment/significant_genes_annotated.csv",
    index=False
)

# Save gene list
genes.to_csv(
    "enrichment/gene_list.txt",
    index=False,
    header=False
)

print("\nFiles created successfully!")

print("enrichment/significant_genes_annotated.csv")
print("enrichment/gene_list.txt")