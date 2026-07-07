import pandas as pd
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

# Load differential expression results
df = pd.read_csv("data/processed/differential_expression.csv")

print("Differential expression file loaded!")
print(df.shape)

# Assign colors
colors = []

for value in df["Log2FC"]:
    if value > 1:
        colors.append("red")
    elif value < -1:
        colors.append("blue")
    else:
        colors.append("gray")

# Close any previously opened figures
plt.close('all')

# Create figure
plt.figure(figsize=(10,6))

plt.scatter(
    df["Log2FC"],
    range(len(df)),
    c=colors,
    s=5
)

plt.xlabel("Log2 Fold Change")
plt.ylabel("Genes")
plt.title("Volcano-style Plot of Muscle Aging Biomarkers")

# Save figure
plt.savefig("figures/volcano_plot.png", dpi=300)

# Close current figure
plt.close()

print("Volcano plot saved successfully!")