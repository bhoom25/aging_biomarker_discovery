import pandas as pd

# Load the RNA-seq dataset
df = pd.read_csv("data/raw/GSE164471_GESTALT_Muscle_ENSG_counts_annotated.csv.gz")

print("Dataset loaded successfully!")

# Extract only sample columns
sample_columns = [col for col in df.columns if col.startswith("MUSCLE_")]

print("Number of samples:", len(sample_columns))

print("\nFirst 5 sample names:")

for sample in sample_columns[:5]:
    print(sample)
    # Store metadata for each sample
metadata = []
# Loop through all sample names
for sample in sample_columns:

    # Split the sample name into parts
    parts = sample.split("_")

    # Extract age
    age = int(parts[1].replace("AGE", ""))

    # Extract sex
    sex = parts[2]

    # Extract age group
    age_group = parts[3] + "_" + parts[4]

    # Store the information
    metadata.append({
        "Sample": sample,
        "Age": age,
        "Sex": sex,
        "Age_Group": age_group
    })
    # Convert list into a DataFrame
metadata_df = pd.DataFrame(metadata)

# Display first five rows
print(metadata_df.head())
# Save metadata to CSV
metadata_df.to_csv("data/metadata/sample_metadata.csv", index=False)

print("\nMetadata saved successfully!")