import pandas as pd

print("Libraries imported successfully!")

top = pd.read_csv("results/top20_biomarkers.csv")

print("Top biomarkers loaded!")
print(top[["Gene_Name", "Log2FC"]])
gene_functions = {

    "CKB":"Energy metabolism in skeletal muscle",

    "BMP3":"Bone and muscle development",

    "ADAMTSL4":"Extracellular matrix organization",

    "BEND4":"DNA binding and gene regulation",

    "RBMY1HP":"RNA binding protein",

    "RBMY1J":"RNA binding protein",

    "RBMY1F":"RNA binding protein",

    "RBMY1B":"RNA binding protein",

    "RBMY1A1":"RNA binding protein",

    "DAZ3":"Male germ cell development",

    "FAM154A":"Poorly characterized protein",

    "LINC00616":"Long non-coding RNA",

    "KRTAP19-3":"Keratin associated protein"

}
top["Function"] = top["Gene_Name"].map(gene_functions)
top["Function"] = top["Function"].fillna(
    "Function under investigation"
)
print(top[
    ["Gene_Name",
     "Log2FC",
     "Function"]
])
top.to_csv(
    "results/top20_biomarkers_annotated.csv",
    index=False
)

print("Functional annotation completed successfully!")