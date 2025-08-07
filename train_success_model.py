import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib

# Paths
input_path = "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data\\cleaned_titles.csv"
model_dir = "models"
os.makedirs(model_dir, exist_ok=True)

# 1️ Load Cleaned Titles Data
df = pd.read_csv(input_path)

# 2️ Data Cleaning for Modeling
# Handle missing values
df = df.dropna(
    subset=["release_year", "duration"]
)  # Drop rows missing important fields


# Convert duration (e.g., "90 min" or "1 Season") to minutes
def extract_minutes(duration):
    if "min" in duration:
        return int(duration.split()[0])
    elif "Season" in duration or "seasons" in duration:
        return int(duration.split()[0]) * 60  # Approximate 1 season = 1 hour
    else:
        return np.nan


df["duration_minutes"] = df["duration"].apply(extract_minutes)
df = df.dropna(subset=["duration_minutes"])

# 3️ Create Target Column: Hit (1) vs Flop (0)
# We'll use 'rating' as a proxy to label a title as hit or flop
df["label"] = df["rating"].apply(lambda x: 1 if x in ["TV-14", "R", "PG-13"] else 0)

# 4️ Select Features and Target
features = ["release_year", "duration_minutes"]
X = df[features]
y = df["label"]

# 5️ Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6️ Train Random Forest Classifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 7️ Evaluate the Model
y_pred = model.predict(X_test)
print("🔍 Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\n🔍 Classification Report:\n", classification_report(y_test, y_pred))

# 8️ Save Model and Feature Columns
joblib.dump(model, os.path.join(model_dir, "success_predictor.pkl"))
joblib.dump(features, os.path.join(model_dir, "feature_columns.pkl"))

print(f"\n Model saved to: {os.path.join(model_dir, 'success_predictor.pkl')}")
print(f" Features saved to: {os.path.join(model_dir, 'feature_columns.pkl')}")
