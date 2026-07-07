import pandas as pd
import numpy as np

print("Libraries imported successfully!")

# =====================================
# Load datasets
# =====================================

significant = pd.read_csv(
    "results/significant_genes.csv"
)

print("Significant genes loaded!")
print(significant.shape)

annotation = pd.read_csv(
    "data/processed/gene_annotation.csv"
)

print("Gene annotation loaded!")
print(annotation.shape)

rf = pd.read_csv(
    "results/random_forest_top20.csv"
)

print("Random Forest results loaded!")
print(rf.shape)

hub = pd.read_csv(
    "results/hub_genes.csv"
)

print("Hub genes loaded!")
print(hub.shape)

# =====================================
# Rename annotation column
# =====================================

annotation = annotation.rename(
    columns={
        "HG19en82 Gene Name": "Gene_Name"
    }
)

# =====================================
# Merge Gene Annotation
# =====================================

final = significant.merge(
    annotation[["Tracking_ID", "Gene_Name"]],
    on="Tracking_ID",
    how="left"
)

# =====================================
# Merge Random Forest Importance
# =====================================

final = final.merge(
    rf,
    on="Tracking_ID",
    how="left"
)

# =====================================
# Merge STRING Hub Genes
# =====================================

final = final.merge(
    hub,
    left_on="Gene_Name",
    right_on="Gene",
    how="left"
)

# =====================================
# Fill Missing Values
# =====================================

final["Importance"] = final["Importance"].fillna(0)

final["Interaction_Count"] = final["Interaction_Count"].fillna(0)

# =====================================
# Calculate Biomarker Score
# =====================================

final["Biomarker_Score"] = (
    abs(final["Log2FC"])
    + (final["Importance"] * 100)
    + (final["Interaction_Count"] * 0.1)
)

# =====================================
# Rank Biomarkers
# =====================================

final = final.sort_values(
    by="Biomarker_Score",
    ascending=False
)

final.insert(
    0,
    "Rank",
    range(1, len(final) + 1)
)

# =====================================
# Select Final Columns
# =====================================

final = final[
    [
        "Rank",
        "Tracking_ID",
        "Gene_Name",
        "Young_Mean",
        "Aged_Mean",
        "Log2FC",
        "P_Value",
        "Adjusted_P_Value",
        "Importance",
        "Interaction_Count",
        "Biomarker_Score"
    ]
]

print("\nTop 20 Final Biomarkers\n")
print(final.head(20))

# =====================================
# Save Results
# =====================================

final.to_csv(
    "results/final_biomarkers.csv",
    index=False
)

print("\nFinal biomarker identification completed successfully!")
print("File saved as results/final_biomarkers.csv")