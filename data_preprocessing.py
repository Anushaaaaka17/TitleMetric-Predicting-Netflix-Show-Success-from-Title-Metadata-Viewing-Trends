import pandas as pd
import os

# Set input and output paths
titles_path = os.path.join(
    "data",
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\data\\netflix_titles datset.csv",
)
users_path = os.path.join(
    "data",
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\data\\netflix_users dataset.csv",
)
output_dir = "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data"
os.makedirs(output_dir, exist_ok=True)

# 1. Load titles dataset
titles_df = pd.read_csv(titles_path)

# Drop duplicates
titles_df.drop_duplicates(inplace=True)

# Handle missing values
titles_df.dropna(subset=["title", "listed_in", "release_year"], inplace=True)
titles_df.fillna("Unknown", inplace=True)

# Convert date_added to datetime
titles_df["date_added"] = pd.to_datetime(titles_df["date_added"], errors="coerce")

# Split genres into lists
titles_df["genres"] = titles_df["listed_in"].apply(
    lambda x: [genre.strip() for genre in x.split(",")]
)

# Save cleaned titles
cleaned_titles_path = os.path.join(output_dir, "cleaned_titles.csv")
titles_df.to_csv(cleaned_titles_path, index=False)
print(f" Cleaned titles saved to: {cleaned_titles_path}")

# 2. Load and process user dataset
users_df = pd.read_csv(users_path)

# Handle missing Watch_Time_Hours
if "Watch_Time_Hours" not in users_df.columns:
    print(" 'Watch_Time_Hours' column not found. Creating with default value 0.")
    users_df["Watch_Time_Hours"] = 0

# Convert hours to minutes
users_df["Watch_Time_Minutes"] = users_df["Watch_Time_Hours"] * 60

# Convert Last_Login to datetime
users_df["Last_Login"] = pd.to_datetime(users_df["Last_Login"], errors="coerce")

# Save cleaned users
cleaned_users_path = os.path.join(output_dir, "cleaned_users.csv")
users_df.to_csv(cleaned_users_path, index=False)
print(f"Cleaned users saved to: {cleaned_users_path}")
