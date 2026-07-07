import pandas as pd

# Load the metadata
metadata = pd.read_csv("data/metadata/sample_metadata.csv")

print("Metadata loaded successfully!")
print(metadata.head())
# Create experimental groups
metadata["Experimental_Group"] = "Middle"

metadata.loc[metadata["Age"] <= 49, "Experimental_Group"] = "Young"
metadata.loc[metadata["Age"] >= 65, "Experimental_Group"] = "Aged"
print(metadata.head(10))
print("\nSamples in each group:")
print(metadata["Experimental_Group"].value_counts())
metadata.to_csv(
    "data/metadata/sample_metadata.csv",
    index=False
)

print("\nUpdated metadata saved successfully!")