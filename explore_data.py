# explore_data.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load data
titles_df = pd.read_csv(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\data\\netflix_titles datset.csv"
)
users_df = pd.read_csv(
    "C:\\Users\\anush\\OneDrive\\Desktop\\NetFlixWiz-Project\\data\\netflix_users dataset.csv"
)

# Set plot style
sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)


# 1. Top Genres
def plot_top_genres():
    genres = titles_df["listed_in"].str.split(", ").explode()
    top_genres = genres.value_counts().head(10)
    top_genres.plot(kind="barh", title="Top 10 Genres")
    plt.xlabel("Number of Titles")
    plt.tight_layout()
    plt.savefig("visuals/top_genres.png")
    plt.clf()


# 2. Watch Time Distribution
def plot_watch_time_distribution():
    sns.histplot(users_df["Watch_Time_Hours"], bins=20, kde=True)
    plt.title("Watch Time Distribution")
    plt.xlabel("Hours Watched")
    plt.tight_layout()
    plt.savefig("visuals/watch_time_distribution.png")
    plt.clf()


# 3. Age vs Watch Time
def plot_age_vs_watch_time():
    sns.scatterplot(
        data=users_df, x="Age", y="Watch_Time_Hours", hue="Subscription_Type"
    )
    plt.title("Age vs Watch Time")
    plt.tight_layout()
    plt.savefig("visuals/age_vs_watch_time.png")
    plt.clf()


# 4. Subscription Type Count
def plot_subscription_types():
    users_df["Subscription_Type"].value_counts().plot(kind="pie", autopct="%1.1f%%")
    plt.title("Subscription Type Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("visuals/subscription_type.png")
    plt.clf()


# 5. Titles by Country
def plot_titles_by_country():
    countries = titles_df["country"].dropna().str.split(", ").explode()
    countries.value_counts().head(10).plot(
        kind="bar", title="Top 10 Countries by Titles"
    )
    plt.ylabel("Number of Titles")
    plt.tight_layout()
    plt.savefig("visuals/titles_by_country.png")
    plt.clf()


# 6. WordCloud from Descriptions
def plot_wordcloud_descriptions():
    text = " ".join(titles_df["description"].dropna())
    wc = WordCloud(width=1000, height=500, background_color="black").generate(text)
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title("WordCloud of Descriptions")
    plt.tight_layout()
    plt.savefig("visuals/description_wordcloud.png")
    plt.clf()


# 7. Correlation Heatmap
def plot_correlation():
    df = users_df.copy()
    df = df.select_dtypes(include=["int64", "float64"])  # numeric only
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("visuals/user_correlation_heatmap.png")
    plt.clf()


# Run all visualizations
if __name__ == "__main__":
    print(" Generating EDA Visualizations...")
    plot_top_genres()
    plot_watch_time_distribution()
    plot_age_vs_watch_time()
    plot_subscription_types()
    plot_titles_by_country()
    plot_wordcloud_descriptions()
    plot_correlation()
    print(" EDA graphs saved in /visuals/")
