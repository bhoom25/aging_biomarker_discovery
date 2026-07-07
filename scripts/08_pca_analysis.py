import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

print("Libraries imported successfully!")
expression = pd.read_csv("data/processed/filtered_expression.csv")

print("Filtered expression matrix loaded!")
print(expression.shape)
gene_ids = expression["Tracking_ID"]

expression_values = expression.drop(columns=["Tracking_ID"])
expression_transposed = expression_values.T

print(expression_transposed.shape)
pca = PCA(n_components=2)

principal_components = pca.fit_transform(expression_transposed)

print(principal_components.shape)
pca_df = pd.DataFrame(
    principal_components,
    columns=["PC1", "PC2"]
)

print(pca_df.head())
plt.figure(figsize=(8,6))

plt.scatter(
    pca_df["PC1"],
    pca_df["PC2"]
)

plt.title("PCA of Muscle RNA-seq Samples")

plt.xlabel("Principal Component 1")

plt.ylabel("Principal Component 2")

plt.savefig("figures/PCA_plot.png")

plt.show()

print("PCA plot saved successfully!")