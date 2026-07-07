import pandas as pd

# Load the dataset
df = pd.read_csv("data/raw/GSE164471_GESTALT_Muscle_ENSG_counts_annotated.csv.gz")

print("Dataset loaded successfully!")
# Select expression columns
sample_columns = [col for col in df.columns if col.startswith("MUSCLE_")]
expression_df = df[["Tracking_ID"] + sample_columns]

print(expression_df.head())
print("\nExpression matrix shape:")
print(expression_df.shape)
expression_df.to_csv(
    "data/processed/expression_matrix.csv",
    index=False
)

print("\nExpression matrix saved successfully!")

# Select gene annotation columns
annotation_columns = [
    "Tracking_ID",
    "HG19en82 Chromosome",
    "HG19en82 Gene Start (bp)",
    "HG19en82 Gene End (bp)",
    "HG19en82 Gene Length",
    "HG19en82 Strand",
    "HG19en82 % GC Content",
    "HG19en82 Cytoband",
    "HG19en82 Gene Biotype",
    "HG19en82 Gene Name",
    "HG19en82 Description"
]

annotation_df = df[annotation_columns]
print("\nFirst 5 rows of Gene Annotation:")
print(annotation_df.head())
print("\nGene Annotation Shape:")
print(annotation_df.shape)
annotation_df.to_csv(
    "data/processed/gene_annotation.csv",
    index=False
)

print("\nGene annotation saved successfully!")