import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_netflix_data.csv")

print("Dataset Shape:", df.shape)

# Movies vs TV Shows
type_counts = df['type'].value_counts()
print("\nMovies vs TV Shows:")
print(type_counts)

# Top 10 countries producing content
top_countries = df['country'].value_counts().head(10)
print("\nTop 10 Countries:")
print(top_countries)

# Most common genres
top_genres = df['listed_in'].value_counts().head(10)
print("\nTop Genres:")
print(top_genres)

# Content added per year
df['year_added'] = pd.to_datetime(df['date_added']).dt.year
yearly_content = df['year_added'].value_counts().sort_index()

print("\nContent Added Per Year:")
print(yearly_content)
