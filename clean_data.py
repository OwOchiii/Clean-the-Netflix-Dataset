import pandas as pd

df = pd.read_csv('netflix_titles.csv');

# Remove duplicates
df.drop_duplicates(inplace=True)

df['director'] = df['director'].fillna("Unknown", inplace=True)
df['cast'] = df['cast'].fillna("Unknown", inplace=True)
df['country'] = df['country'].fillna("Unknown", inplace=True)

df = df.dropna(subset=['date_added', 'rating', 'duration'])

print(df.shape)          # Should be ~8790 rows
print(df.isnull().sum()) # Should all be 0