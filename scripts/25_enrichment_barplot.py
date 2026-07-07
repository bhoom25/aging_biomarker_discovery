import pandas as pd
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

# Load enrichment summary
df = pd.read_csv("results/enrichment_summary.csv")

print("Enrichment summary loaded!")
print(df.shape)

# Select top 10 pathways
top = df.sort_values(
    by="adjusted_p_value"
).head(10)

# Plot
plt.figure(figsize=(10,6))

plt.barh(
    top["term_name"],
    -top["adjusted_p_value"].apply(lambda x: __import__("math").log10(x))
)

plt.xlabel("-log10(Adjusted P-value)")
plt.ylabel("Pathway")

plt.title("Top Enriched Biological Pathways")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    "results/enrichment_barplot.png",
    dpi=300
)

plt.show()

print("\nEnrichment barplot saved successfully!")