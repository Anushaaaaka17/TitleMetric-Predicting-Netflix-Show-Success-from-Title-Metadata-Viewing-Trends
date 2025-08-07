import pandas as pd
import joblib

# Load model and features
model = joblib.load(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\models\\success_predictor.pkl"
)
feature_cols = joblib.load(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\models\\feature_columns.pkl"
)

# Example new data (replace this with real inputs or batch)
new_titles = pd.DataFrame(
    [
        {
            "release_year": 2023,
            "duration": "120 min",
            "listed_in_Comedy": 1,
            "listed_in_Action": 0,
            "listed_in_Drama": 1,
            "listed_in_Horror": 0,
            "listed_in_Documentaries": 0,
            # Add all other one-hot genre columns as needed...
        }
    ]
)


# Duration preprocessing
def extract_minutes(duration):
    if "min" in duration:
        return int(duration.split()[0])
    elif "Season" in duration or "seasons" in duration:
        return int(duration.split()[0]) * 60
    else:
        return None


new_titles["duration_minutes"] = new_titles["duration"].apply(extract_minutes)
new_titles = new_titles.drop(columns=["duration"])

# Fill missing genre columns (if any)
for col in feature_cols:
    if col not in new_titles.columns:
        new_titles[col] = 0

# Ensure correct column order
X_new = new_titles[feature_cols]

# Predict
predictions = model.predict(X_new)

# Show result
for i, pred in enumerate(predictions):
    result = "Hit " if pred == 1 else "Flop "
    print(f" Title {i+1} → Prediction: {result}")
