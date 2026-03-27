import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv("data/processed/cleaned_netflix_data.csv")
sns.set(style="whitegrid")

# Movies vs TV Shows
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='type')
plt.title("Movies vs TV Shows on Netflix")
plt.savefig("images/movies_vs_tvshows.png")
plt.close()

# Top 10 countries
top_countries = df['country'].value_counts().head(10)

plt.figure(figsize=(8,5))
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title("Top 10 Countries Producing Netflix Content")
plt.savefig("images/top_countries.png")
plt.close()

# Content added per year
df['year_added'] = pd.to_datetime(df['date_added']).dt.year
year_data = df['year_added'].value_counts().sort_index()

plt.figure(figsize=(8,5))
year_data.plot(kind='line')
plt.title("Content Added to Netflix Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.savefig("images/content_per_year.png")
plt.close()

print("Charts saved in images folder")