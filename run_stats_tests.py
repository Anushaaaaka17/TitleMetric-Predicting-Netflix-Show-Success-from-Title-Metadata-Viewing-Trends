import pandas as pd
import scipy.stats as stats

# Load merged dataset
df = pd.read_csv(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\processed_data\\netflix_final_data.csv"
)

# Drop missing values (just in case)
df = df.dropna(subset=["Watch_Time_Hours", "Favorite_Genre", "Subscription_Type"])

# Convert to numeric if needed
df["Watch_Time_Hours"] = pd.to_numeric(df["Watch_Time_Hours"], errors="coerce")

print("\n ANOVA: Does Watch Time vary by Favorite Genre?")
groups = df.groupby("Favorite_Genre")["Watch_Time_Hours"].apply(list)
anova_result = stats.f_oneway(*groups)
print(f"F-statistic: {anova_result.statistic:.2f}, p-value: {anova_result.pvalue:.4f}")

if anova_result.pvalue < 0.05:
    print(" Significant difference in watch time across genres (p < 0.05)")
else:
    print(" No significant difference across genres")

print("\n T-test: Does Subscription Type impact Watch Time?")
premium = df[df["Subscription_Type"] == "Premium"]["Watch_Time_Hours"]
basic = df[df["Subscription_Type"] == "Basic"]["Watch_Time_Hours"]

t_stat, p_val = stats.ttest_ind(premium, basic, equal_var=False)
print(f"T-statistic: {t_stat:.2f}, p-value: {p_val:.4f}")

if p_val < 0.05:
    print(" Significant difference in watch time between Premium and Basic users")
else:
    print(" No significant difference between Premium and Basic users")
