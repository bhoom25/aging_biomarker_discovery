import pandas as pd

file_path = "data/raw/GSE164471_GESTALT_Muscle_ENSG_counts_annotated.csv.gz"

df = pd.read_csv(file_path)

print(df.head())

print(df.shape)
print(df.columns)
print(df.info())
