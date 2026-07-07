import pandas as pd

print("Libraries imported successfully!")
df = pd.read_csv(
    "results/top20_biomarkers_annotated.csv"
)

print("Dataset loaded!")
print(df.shape)
go_categories = {

    "RNA binding protein":"RNA Processing",

    "Energy metabolism in skeletal muscle":"Energy Metabolism",

    "Bone and muscle development":"Muscle Development",

    "Extracellular matrix organization":"Extracellular Matrix",

    "DNA binding and gene regulation":"Gene Regulation",

    "Male germ cell development":"Reproductive Process",

    "Long non-coding RNA":"RNA Regulation",

    "Keratin associated protein":"Structural Protein",

    "Poorly characterized protein":"Unknown",

    "Function under investigation":"Unknown"

}
df["GO_Category"] = df["Function"].map(go_categories)
go_summary = df["GO_Category"].value_counts()

print(go_summary)
go_table = go_summary.reset_index()

go_table.columns = [
    "GO_Category",
    "Gene_Count"
]

print(go_table)
go_table.to_csv(
    "results/go_summary.csv",
    index=False
)

print("GO summary saved successfully!")
import matplotlib.pyplot as plt
plt.figure(figsize=(10,6))

plt.bar(
    go_table["GO_Category"],
    go_table["Gene_Count"]
)

plt.xticks(rotation=45, ha="right")

plt.ylabel("Number of Genes")

plt.title("Gene Ontology Category Summary")

plt.tight_layout()

plt.savefig("figures/go_summary.png")

plt.close()

print("GO summary plot saved successfully!")
