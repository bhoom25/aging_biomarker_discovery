import pandas as pd

print("Preparing gene list for STRING...")

# Load annotated significant genes
df = pd.read_csv("enrichment/significant_genes_annotated.csv")

print("Dataset loaded!")
print(df.shape)

# Keep only valid gene symbols
genes = (
    df["Gene_Name"]
    .dropna()
    .drop_duplicates()
    .sort_values()
)

print("\nNumber of unique genes:", len(genes))

# Save gene list
genes.to_csv(
    "enrichment/string_gene_list.txt",
    index=False,
    header=False
)

print("\nSTRING gene list created successfully!")
print("File saved as enrichment/string_gene_list.txt")