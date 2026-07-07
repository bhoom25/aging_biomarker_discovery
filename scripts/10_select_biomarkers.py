# 10_select_biomarkers.py  (final, working version)
import pandas as pd

print("Libraries imported successfully!")

df = pd.read_csv("results/differential_expression_statistics.csv")
print("Differential expression table loaded!")
print(df.shape)

# Step 1: Strict, FDR-corrected selection
upregulated = df[(df["Adjusted_P_Value"] < 0.05) & (df["Log2FC"] >= 1)]
downregulated = df[(df["Adjusted_P_Value"] < 0.05) & (df["Log2FC"] <= -1)]

n_strict = len(upregulated) + len(downregulated)
print(f"\n[Strict FDR-corrected selection] Significant genes found: {n_strict}")

# Step 2: Fallback to exploratory selection if nothing survives FDR
used_exploratory = False

if n_strict == 0:
    used_exploratory = True
    print("\nNo genes passed the strict FDR threshold (Adjusted_P_Value < 0.05).")
    print("This is expected given ~54,700 genes tested vs. 53 samples.")
    print("Switching to EXPLORATORY selection: raw P-value < 0.05 and |Log2FC| >= 1.")

    upregulated = df[(df["P_Value"] < 0.05) & (df["Log2FC"] >= 1)]
    downregulated = df[(df["P_Value"] < 0.05) & (df["Log2FC"] <= -1)]

print("Upregulated genes:", upregulated.shape)
print("Downregulated genes:", downregulated.shape)

print("\nTop Upregulated Genes")
print(
    upregulated[["Tracking_ID", "Log2FC", "P_Value", "Adjusted_P_Value"]]
    .sort_values(by="Log2FC", ascending=False)
    .head(10)
)

print("\nTop Downregulated Genes")
print(
    downregulated[["Tracking_ID", "Log2FC", "P_Value", "Adjusted_P_Value"]]
    .sort_values(by="Log2FC", ascending=True)
    .head(10)
)

upregulated.to_csv("results/upregulated_genes.csv", index=False)
downregulated.to_csv("results/downregulated_genes.csv", index=False)

# Combine all significant genes
significant_genes = pd.concat(
    [upregulated, downregulated],
    ignore_index=True
)

significant_genes.to_csv(
    "results/significant_genes.csv",
    index=False
)
print("\nUpdated gene lists saved successfully!")

if used_exploratory:
    print("\nNOTE: Selection method used = EXPLORATORY (raw P < 0.05, |Log2FC| >= 1).")
else:
    print("\nNOTE: Selection method used = STRICT (FDR-corrected).")