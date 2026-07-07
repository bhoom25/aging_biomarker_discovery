import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("Libraries imported successfully!")

# Load statistical results
df = pd.read_csv(
    "results/differential_expression_statistics.csv"
)

print("Dataset loaded!")
print(df.shape)

# Calculate -log10 Adjusted P-value
df["MinusLog10FDR"] = -np.log10(df["Adjusted_P_Value"] + 1e-300)

# Define significance
df["Significant"] = (
    (df["Adjusted_P_Value"] < 0.05) &
    (abs(df["Log2FC"]) >= 1)
)

# Assign colors
colors = []

for sig, fc in zip(df["Significant"], df["Log2FC"]):

    if sig and fc > 1:
        colors.append("red")

    elif sig and fc < -1:
        colors.append("blue")

    else:
        colors.append("lightgray")

plt.figure(figsize=(10,8))

plt.scatter(
    df["Log2FC"],
    df["MinusLog10FDR"],
    c=colors,
    s=8,
    alpha=0.7
)

# Threshold lines
plt.axvline(
    x=1,
    color="black",
    linestyle="--"
)

plt.axvline(
    x=-1,
    color="black",
    linestyle="--"
)

plt.axhline(
    y=-np.log10(0.05),
    color="black",
    linestyle="--"
)

# Label top 10 significant genes
top = df[
    df["Significant"]
].sort_values(
    "Adjusted_P_Value"
).head(10)

for _, row in top.iterrows():

    plt.text(
        row["Log2FC"],
        row["MinusLog10FDR"],
        row["Tracking_ID"],
        fontsize=7
    )

plt.xlabel("Log2 Fold Change")
plt.ylabel("-log10(FDR)")
plt.title("Volcano Plot of Differentially Expressed Genes")

plt.tight_layout()

plt.savefig(
    "results/true_volcano_plot.png",
    dpi=300
)

plt.close()

print("\nPublication-quality volcano plot saved!")
print("File: results/true_volcano_plot.png")