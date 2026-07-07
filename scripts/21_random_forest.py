import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

print("Libraries imported successfully!")

# ==========================
# Load expression matrix
# ==========================
expression = pd.read_csv("data/processed/filtered_expression.csv")

print("Expression loaded!")
print(expression.shape)

# ==========================
# Load metadata
# ==========================
metadata = pd.read_csv("data/metadata/sample_metadata.csv")

print("Metadata loaded!")
print(metadata.shape)

# ==========================
# Keep only Young and Aged
# ==========================
metadata = metadata[
    metadata["Experimental_Group"].isin(["Young", "Aged"])
]

print("\nSamples used:")
print(metadata.shape[0])

# ==========================
# Select sample columns
# ==========================
sample_names = metadata["Sample"].tolist()

# Keep only samples present in expression matrix
sample_names = [s for s in sample_names if s in expression.columns]

print("Matched samples:", len(sample_names))

# ==========================
# Prepare ML data
# ==========================
X = expression[sample_names].T

y = metadata.set_index("Sample").loc[sample_names]["Experimental_Group"]

y = y.map({
    "Young": 0,
    "Aged": 1
})

print("Feature matrix:", X.shape)
print("Labels:", y.shape)

# ==========================
# Train/Test split
# ==========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# ==========================
# Random Forest
# ==========================
rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

rf.fit(X_train, y_train)

# ==========================
# Prediction
# ==========================
pred = rf.predict(X_test)

print("\nAccuracy:")
print(accuracy_score(y_test, pred))

print("\nClassification Report")
print(classification_report(y_test, pred))

# ==========================
# Feature Importance
# ==========================
importance = pd.DataFrame({
    "Tracking_ID": expression["Tracking_ID"],
    "Importance": rf.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

top20 = importance.head(20)

print("\nTop 20 Important Genes")
print(top20)

top20.to_csv(
    "results/random_forest_top20.csv",
    index=False
)

# ==========================
# Plot
# ==========================
plt.figure(figsize=(10,6))

plt.barh(
    top20["Tracking_ID"],
    top20["Importance"]
)

plt.gca().invert_yaxis()

plt.xlabel("Importance Score")
plt.title("Random Forest Feature Importance")

plt.tight_layout()

plt.savefig(
    "results/random_forest_importance.png",
    dpi=300
)

plt.close()

print("\nRandom Forest analysis completed successfully!")
