import pandas as pd
import matplotlib.pyplot as plt

print("Libraries imported successfully!")
# Load filtered expression matrix
df = pd.read_csv("data/processed/filtered_expression.csv")

print("Filtered expression matrix loaded!")
print(df.shape)
sample_columns = df.columns[1:]

print("Number of samples:")
print(len(sample_columns))
top50 = df.head(50)

print("Top genes selected:")
print(top50.shape)
heatmap_data = top50[sample_columns]

print(heatmap_data.shape)
plt.figure(figsize=(14,8))

plt.imshow(
    heatmap_data,
    aspect="auto",
    cmap="viridis"
)

plt.colorbar(label="Expression")

plt.title("Top 50 Gene Expression Heatmap")

plt.xlabel("Samples")

plt.ylabel("Genes")
plt.savefig(
    "figures/heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Heatmap saved successfully!")