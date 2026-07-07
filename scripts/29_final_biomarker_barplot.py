import pandas as pd
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

# Load final biomarkers
df = pd.read_csv(
    "results/final_biomarkers.csv"
)

print("Final biomarkers loaded!")
print(df.shape)

# Select Top 20
top20 = df.head(20)

print("\nTop 20 Biomarkers")
print(top20[["Gene_Name", "Biomarker_Score"]])

# Plot
plt.figure(figsize=(10,8))

plt.barh(
    top20["Gene_Name"],
    top20["Biomarker_Score"]
)

plt.gca().invert_yaxis()

plt.xlabel("Biomarker Score")

plt.ylabel("Gene")

plt.title("Top 20 Aging Biomarkers")

plt.tight_layout()

plt.savefig(
    "results/top20_biomarker_barplot.png",
    dpi=300
)

plt.show()

print("\nFigure saved successfully!")
print("results/top20_biomarker_barplot.png")