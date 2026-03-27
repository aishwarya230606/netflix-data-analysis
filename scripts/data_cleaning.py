import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/netflix_titles.csv")

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Fill missing values
df['country'] = df['country'].fillna("Unknown")
df['director'] = df['director'].fillna("Unknown")
df['cast'] = df['cast'].fillna("Unknown")

# Fill ratings
df['rating'] = df['rating'].fillna(df['rating'].mode()[0])

# Drop duplicates
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv("data/processed/cleaned_netflix_data.csv", index=False)

print("Data cleaning completed. Cleaned file saved.")