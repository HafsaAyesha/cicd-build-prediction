
import os
import pandas as pd
import joblib

# File locations inside Docker container
MODEL_PATH = "/app/model.pkl"
INPUT_PATH = "/input/data/cicd_build_test_data.csv"
OUTPUT_PATH = "/output/predictions.csv"

# 1. Load trained model
model = joblib.load(MODEL_PATH)

# 2. Read test data
data = pd.read_csv(INPUT_PATH)

# 3. Exclude target variable if it exists
X = data.drop(columns=["build_status"], errors="ignore")

# 4. Check required features
expected_features = list(model.feature_names_in_)

missing_features = [
    col for col in expected_features
    if col not in X.columns
]

if missing_features:
    raise ValueError(
        f"Missing required features: {missing_features}"
    )

# 5. Keep the original feature order
X = X[expected_features]

# 6. Generate predictions
predictions = model.predict(X)

# 7. Prepare results
results = pd.DataFrame({
    "predicted_build_status": predictions
})

# Include confidence when available
probabilities = model.predict_proba(X)
results["prediction_confidence"] = probabilities.max(axis=1)

# 8. Create output directory
os.makedirs("/output", exist_ok=True)

# 9. Save predictions
results.to_csv(OUTPUT_PATH, index=False)

print("Predictions generated successfully!")
print(results)
print(f"\nResults saved to: {OUTPUT_PATH}")
