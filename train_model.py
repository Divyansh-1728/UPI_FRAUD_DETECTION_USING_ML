import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import LinearSVC

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    confusion_matrix,
    classification_report
)

# Load Dataset
print("Loading PaySim Dataset...")

df = pd.read_csv("dataset/paysim dataset.csv")

print("Dataset Loaded Successfully!")
print("Original Dataset Shape:", df.shape)

# Take 1 million sample
df = df.sample(n=1000000, random_state=42)

print("Training Dataset Shape:", df.shape)

# Features and Target
features = [
    "step",
    "type",
    "amount",
    "oldbalanceOrg",
    "oldbalanceDest"
]

numeric_features = [
    "step",
    "amount",
    "oldbalanceOrg",
    "oldbalanceDest"
]

X = df[features]
y = df["isFraud"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))


# Preprocessing function
def create_preprocessor():

    return ColumnTransformer([
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            ["type"]
        ),
        (
            "numerical",
            StandardScaler(),
            numeric_features
        )
    ])


# Evaluation function
def evaluate_model(model, name):

    print(f"\n========== {name} RESULTS ==========")

    y_pred = model.predict(X_test)

    if hasattr(model, "predict_proba"):
        y_score = model.predict_proba(X_test)[:, 1]
    else:
        y_score = model.decision_function(X_test)

    print("Accuracy:",
          round(accuracy_score(y_test, y_pred) * 100, 2), "%")

    print("Precision:",
          round(precision_score(y_test, y_pred, zero_division=0) * 100, 2), "%")

    print("Recall:",
          round(recall_score(y_test, y_pred, zero_division=0) * 100, 2), "%")

    print("F1 Score:",
          round(f1_score(y_test, y_pred, zero_division=0) * 100, 2), "%")

    print("ROC-AUC:",
          round(roc_auc_score(y_test, y_score), 4))

    print("PR-AUC:",
          round(average_precision_score(y_test, y_score), 4))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, zero_division=0))


# =====================================
# 1. RANDOM FOREST CLASSIFIER
# =====================================

print("\nTraining Random Forest Model...")

rf_model = Pipeline([
    ("preprocessor", create_preprocessor()),
    ("classifier", RandomForestClassifier(
        n_estimators=50,
        random_state=42,
        class_weight="balanced_subsample",
        n_jobs=-1
    ))
])

rf_model.fit(X_train, y_train)

print("Random Forest Training Completed!")

evaluate_model(rf_model, "RANDOM FOREST")

joblib.dump(rf_model, "random_forest_model.pkl")

print("\nRandom Forest Model Saved!")


# =====================================
# 2. SUPPORT VECTOR MACHINE (SVM)
# =====================================

print("\nTraining SVM Model...")

svm_model = Pipeline([
    ("preprocessor", create_preprocessor()),
    ("classifier", LinearSVC(
        random_state=42,
        class_weight="balanced",
        max_iter=5000,
        dual="auto"
    ))
])

svm_model.fit(X_train, y_train)

print("SVM Training Completed!")

evaluate_model(svm_model, "SUPPORT VECTOR MACHINE")

joblib.dump(svm_model, "svm_fraud_model.pkl")

print("\nSVM Model Saved!")


print("\n===================================")
print("BOTH MODELS TRAINED SUCCESSFULLY!")
print("===================================")