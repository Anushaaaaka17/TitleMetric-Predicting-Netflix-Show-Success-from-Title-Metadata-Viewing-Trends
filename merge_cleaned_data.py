import pandas as pd

# Load cleaned data
titles = pd.read_csv("processed_data/cleaned_titles.csv")
users = pd.read_csv("processed_data/cleaned_users.csv")

#  Keep it small for faster processing
titles = titles.head(200)
users = users.head(100)

# Create temporary key for cross join
titles["key"] = 1
users["key"] = 1

# Cross join
df_merged = pd.merge(titles, users, on="key").drop("key", axis=1)

# Save final merged dataset
df_merged.to_csv("processed_data/netflix_final_data.csv", index=False)

print(" Final merged dataset saved to: processed_data/netflix_final_data.csv")
print(f" Total records: {df_merged.shape[0]}")
