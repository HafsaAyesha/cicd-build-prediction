
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# 1. Load training dataset
data = pd.read_csv("test/input/cicd_build_training_dataset.csv")

print("Dataset loaded successfully.")
print("Dataset shape:", data.shape)


# 2. Check required target column
if "build_status" not in data.columns:
    raise ValueError("Dataset must contain a 'build_status' column.")

# Remove rows where target is missing
data = data.dropna(subset=["build_status"])

# Separate features and target
X = data.drop(columns=["build_status"])
y = data["build_status"]

# Remove rows with no feature information
valid_rows = X.notna().any(axis=1)
X = X.loc[valid_rows]
y = y.loc[valid_rows]

if y.nunique() < 2:
    raise ValueError(
        "Training requires at least two different build_status classes."
    )

print("\nBuild status distribution:")
print(y.value_counts())


# 3. Identify numeric and categorical columns
numeric_features = X.select_dtypes(include=["number"]).columns.tolist()
categorical_features = X.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

# Handle any remaining unsupported column types
other_features = [
    col for col in X.columns
    if col not in numeric_features + categorical_features
]

categorical_features += other_features


# 4. Preprocess numerical and categorical data
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])


# 5. Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 6. Create Random Forest model
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])


# 7. Train model
print("\nTraining Random Forest model...")
model.fit(X_train, y_train)


# 8. Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Evaluation")
print("----------------")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))


# 9. Save trained model
joblib.dump(model, "model.pkl")

print("\nModel saved successfully as model.pkl")
