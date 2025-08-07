import pandas as pd

# Load cleaned & merged datasets
titles = pd.read_csv(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data\\cleaned_titles.csv"
)
users = pd.read_csv(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data\\cleaned_users.csv"
)
viewing = pd.read_csv(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data\\viewing_pattern.csv"
)


# Merge viewing + users
user_view = pd.merge(viewing, users, on="user_id", how="left")

# Merge with titles
full_data = pd.merge(user_view, titles, on="show_id", how="left")

# Drop columns not needed for Power BI
drop_cols = ["description", "cast", "director"]
full_data.drop(
    columns=[col for col in drop_cols if col in full_data.columns], inplace=True
)

# Export final dataset
full_data.to_csv("processed_data/final_powerbi_dataset.csv", index=False)

print(" Power BI dataset exported to 'processed_data/final_powerbi_dataset.csv'")
