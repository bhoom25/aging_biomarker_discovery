import pandas as pd
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

df = pd.read_csv(
    "data/processed/differential_expression_annotated.csv"
)

print("Dataset loaded!")
print(df.shape)

df["Abs_Log2FC"] = df["Log2FC"].abs()

print(df[["Gene_Name", "Log2FC", "Abs_Log2FC"]].head())
top20 = df.sort_values(
    by="Abs_Log2FC",
    ascending=False
)
top20 = top20.head(20)

print(top20[["Gene_Name", "Log2FC"]])
top20.to_csv(
    "results/top20_biomarkers.csv",
    index=False
)

print("Top 20 biomarkers saved successfully!")
plt.figure(figsize=(12,8))

plt.barh(
    top20["Gene_Name"],
    top20["Log2FC"]
)

plt.xlabel("Log2 Fold Change")
plt.ylabel("Gene")
plt.title("Top 20 Aging Biomarkers")

plt.tight_layout()

plt.savefig("figures/top20_biomarkers.png")

plt.close()

print("Bar plot saved successfully!")