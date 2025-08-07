import pandas as pd
import joblib
import shap
import matplotlib.pyplot as plt

# Paths
model_path = "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\models\\success_predictor.pkl"
feature_path = "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\models\\feature_columns.pkl"
data_path = "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data\\cleaned_titles.csv"

# 1️ Load Model, Features & Data
model = joblib.load(model_path)
feature_cols = joblib.load(feature_path)
df = pd.read_csv(data_path)


# 2️ Prepare Data for SHAP
# Process duration column
def extract_minutes(duration):
    if "min" in duration:
        return int(duration.split()[0])
    elif "Season" in duration or "seasons" in duration:
        return int(duration.split()[0]) * 60
    else:
        return None


df["duration_minutes"] = df["duration"].apply(extract_minutes)
df = df.dropna(subset=["duration_minutes"])

# Add label as in training
df["label"] = df["rating"].apply(lambda x: 1 if x in ["TV-14", "R", "PG-13"] else 0)

# Select feature matrix
X = df[feature_cols]

# 3️ Explain with SHAP
explainer = shap.Explainer(model, X)
shap_values = explainer(X)

# 4️ Plot Summary
print(" Generating SHAP summary plot...")
shap.summary_plot(shap_values, X)

# Optional: Force plot for 1 sample (if needed)
# shap.plots.force(shap_values[0])
