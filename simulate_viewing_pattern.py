import pandas as pd
import random

# Load cleaned datasets
users = pd.read_csv(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data\\cleaned_users.csv"
)
titles = pd.read_csv(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data\\cleaned_titles.csv"
)

# Simulate viewing pattern: each user watched 10 random titles
viewing_data = []
for user_id in users["user_id"]:
    watched_shows = random.sample(list(titles["show_id"]), 10)
    for show_id in watched_shows:
        watch_time = random.randint(10, 200)  # Simulated watch time in hours
        viewing_data.append(
            {"user_id": user_id, "show_id": show_id, "watch_time_hours": watch_time}
        )

# Convert to DataFrame
viewing_df = pd.DataFrame(viewing_data)

# Save to CSV
viewing_df.to_csv("processed_data/viewing_pattern.csv", index=False)
print("✅ Simulated viewing data saved to: processed_data/viewing_pattern.csv")
