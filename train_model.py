import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib

# ---------------------------------
# LOAD DATASET
# ---------------------------------
data = pd.read_csv("diabetes.csv")

# Handle missing values
data.fillna(data.mean(), inplace=True)

# ---------------------------------
# SPLIT FEATURES & TARGET
# ---------------------------------
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------------------------
# TRAIN MODEL
# ---------------------------------
model = LogisticRegression(max_iter=2000, solver="liblinear")
model.fit(X_train, y_train)

# ---------------------------------
# EVALUATE MODEL
# ---------------------------------
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Model Training Completed")
print(f"Accuracy: {accuracy*100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# ---------------------------------
# SAVE MODEL
# ---------------------------------
joblib.dump(model, "diabetes_model.pkl")

print("\nModel saved successfully as diabetes_model.pkl")
