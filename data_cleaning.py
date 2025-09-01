import pandas as pd

# Load datasets
games = pd.read_csv('C:\\Users\\ruchi\\OneDrive\\Desktop\\streamlit_app\\games.csv')
vgsales = pd.read_csv('C:\\Users\\ruchi\\OneDrive\\Desktop\\streamlit_app\\vgsales.csv')

# Preview data
print(games.head())
print(vgsales.head())

# Data Cleaning - games.csv
games.drop_duplicates(inplace=True)
games.fillna({'Rating': games['Rating'].mean(),
              'Plays': 0,
              'Backlogs': 0,
              'Wishlist': 0,
              'Release Date': 'Unknown',
              'Platform': 'Unknown',
              'Team': 'Unknown'}, inplace=True)

# Normalize text fields (lowercase and strip)
games['Genres'] = games['Genres'].str.lower().str.strip()
games['Platform'] = games['Platform'].str.lower().str.strip()
games['Team'] = games['Team'].str.lower().str.strip()

# Convert Release Date to datetime, coerce errors
games['Release Date'] = pd.to_datetime(games['Release Date'], errors='coerce')

# Data Cleaning - vgsales.csv
vgsales.drop_duplicates(inplace=True)
vgsales.fillna({'Year': 0,
                'Publisher': 'Unknown',
                'Genre': 'unknown',
                'Platform': 'unknown'}, inplace=True)

vgsales['Genre'] = vgsales['Genre'].str.lower().str.strip()
vgsales['Platform'] = vgsales['Platform'].str.lower().str.strip()
vgsales['Publisher'] = vgsales['Publisher'].str.lower().str.strip()

# Convert Year to int, replace invalid with 0
vgsales['Year'] = pd.to_numeric(vgsales['Year'], errors='coerce').fillna(0).astype(int)

# Save cleaned data for loading into MySQL
games.to_csv('C:\\Users\\ruchi\\OneDrive\\Desktop\\streamlit_app\\cleaned_games.csv', index=False)
vgsales.to_csv('C:\\Users\\ruchi\\OneDrive\\Desktop\\streamlit_app\\cleaned_sales.csv', index=False)
