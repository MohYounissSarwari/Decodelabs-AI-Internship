import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)


# ============================================================
# AI INTERNSHIP - PROJECT 2
# Data Classification Using AI
# ============================================================


# ============================================================
# STEP 1: LOAD DATASET
# ============================================================

df = pd.read_excel("Dataset for Data Analytics.xlsx")

print("=" * 60)
print("AI INTERNSHIP - PROJECT 2")
print("DATA CLASSIFICATION USING AI")
print("=" * 60)

print("\nDataset loaded successfully!")

print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])


# ============================================================
# STEP 2: SELECT FEATURES AND TARGET
# ============================================================

features = [
    "UnitPrice",
    "TotalPrice"
]

X = df[features]
y = df["Quantity"]

print("\n--- Features Selected ---")

for feature in features:
    print("-", feature)

print("\nTarget:")
print("- Quantity")

print("\n--- Quantity Classes ---")
print(y.value_counts().sort_index())


# ============================================================
# STEP 3: FEATURE SCALING
# ============================================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("\n--- Preprocessing ---")
print("Method: StandardScaler")
print("Scaling completed successfully!")


# ============================================================
# STEP 4: TRAIN / TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\n--- Train/Test Split ---")
print("Total samples:", len(X_scaled))
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

print("\nTraining percentage: 80%")
print("Testing percentage: 20%")


# ============================================================
# STEP 5: KNN CLASSIFICATION
# ============================================================

model = KNeighborsClassifier(n_neighbors=5)

print("\n--- Classification Algorithm ---")
print("Algorithm: K-Nearest Neighbors (KNN)")
print("K value: 5")

model.fit(X_train, y_train)

print("\nModel trained successfully!")


# ============================================================
# STEP 6: MAKE PREDICTIONS
# ============================================================

print("\n--- Making Predictions ---")

y_pred = model.predict(X_test)

print("Predictions completed!")
print("Number of predictions:", len(y_pred))

print("\nFirst 10 Predictions:")

for i in range(10):
    print(
        "Actual Quantity:",
        y_test.iloc[i],
        "| Predicted Quantity:",
        y_pred[i]
    )


# ============================================================
# STEP 7: MODEL ACCURACY
# ============================================================

accuracy = accuracy_score(y_test, y_pred)

correct_predictions = sum(y_test == y_pred)

print("\n--- Model Evaluation ---")

print("Correct predictions:", correct_predictions)
print("Total test samples:", len(y_test))
print("Accuracy:", round(accuracy, 4))
print("Accuracy Percentage:", round(accuracy * 100, 2), "%")


# ============================================================
# STEP 8: CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(y_test, y_pred)

print("\n--- Confusion Matrix ---")

print("Rows = Actual Quantity")
print("Columns = Predicted Quantity")

print("\n", cm)

print("\nQuantity Classes:")

for i, class_name in enumerate(model.classes_):
    print(i, "=", class_name)


# ============================================================
# STEP 9: CLASSIFICATION REPORT
# ============================================================

print("\n--- Classification Report ---")

report = classification_report(
    y_test,
    y_pred,
    target_names=[str(x) for x in model.classes_]
)

print(report)


# ============================================================
# FINAL RESULT
# ============================================================

print("=" * 60)
print("PROJECT 2 COMPLETED")
print("=" * 60)

print("\nFinal Model:")
print("Algorithm: K-Nearest Neighbors (KNN)")
print("Target: Quantity")
print("Features: UnitPrice, TotalPrice")
print("Training/Test Split: 80% / 20%")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nIMPORTANT NOTE:")
print("TotalPrice has a direct mathematical relationship")
print("with Quantity and UnitPrice in this dataset.")
print("Therefore, the very high accuracy should be")
print("interpreted in the context of this dataset.")