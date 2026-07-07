import pandas as pd

print("Libraries imported successfully!")

# Load STRING interactions
string_df = pd.read_csv(
    "enrichment/string_interactions.tsv",
    sep="\t",
    comment="#",
    header=None
)

# Assign column names
string_df.columns = [
    "node1",
    "node2",
    "node1_string_id",
    "node2_string_id",
    "neighborhood",
    "fusion",
    "cooccurrence",
    "homology",
    "coexpression",
    "experimental",
    "database",
    "textmining",
    "combined_score"
]

print("STRING interaction table loaded!")
print(string_df.shape)

# Count the number of interactions for each gene
all_nodes = pd.concat([
    string_df["node1"],
    string_df["node2"]
])

hub_genes = (
    all_nodes
    .value_counts()
    .reset_index()
)

hub_genes.columns = [
    "Gene",
    "Interaction_Count"
]

# Sort by interaction count
hub_genes = hub_genes.sort_values(
    by="Interaction_Count",
    ascending=False
)

print("\nTop 20 Hub Genes")
print(hub_genes.head(20))

# Save results
hub_genes.to_csv(
    "results/hub_genes.csv",
    index=False
)

print("\nHub gene analysis completed successfully!")
print("File saved as results/hub_genes.csv")