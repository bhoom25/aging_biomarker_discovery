import pandas as pd
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

# Load expression matrix
expression = pd.read_csv(
    "data/processed/filtered_expression.csv"
)

print("Expression matrix loaded!")
print(expression.shape)

# Load final biomarkers
biomarkers = pd.read_csv(
    "results/final_biomarkers.csv"
)

print("Final biomarkers loaded!")
print(biomarkers.shape)

# Select Top 20 genes
top20 = biomarkers.head(20)

# Filter expression matrix
heatmap = expression[
    expression["Tracking_ID"].isin(top20["Tracking_ID"])
].copy()

# Add gene names
heatmap = heatmap.merge(
    top20[["Tracking_ID", "Gene_Name"]],
    on="Tracking_ID"
)

# Remove Tracking_ID
heatmap = heatmap.drop(columns=["Tracking_ID"])

# Use gene names as index
heatmap = heatmap.set_index("Gene_Name")

print("\nHeatmap matrix")
print(heatmap.shape)

# Plot
plt.figure(figsize=(16,8))

plt.imshow(
    heatmap,
    aspect="auto",
    interpolation="nearest"
)

plt.colorbar(label="Expression")

plt.yticks(
    range(len(heatmap.index)),
    heatmap.index
)

plt.xticks([])

plt.title("Top 20 Biomarker Expression Heatmap")

plt.tight_layout()

plt.savefig(
    "results/top20_biomarker_heatmap.png",
    dpi=300
)

plt.show()

print("\nHeatmap saved successfully!")
print("results/top20_biomarker_heatmap.png")