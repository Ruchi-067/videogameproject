import pandas as pd
from sqlalchemy import create_engine

# Replace with your MySQL credentials
username = 'root'
password = 'ruchi17'
host = 'localhost'
database = 'video_game_analytics'

connection_string = f'mysql+pymysql://{"root"}:{"ruchi17"}@{"localhost"}//{"video_game_analytics"}'
engine = create_engine("sqlite:///C:/Users/ruchi/OneDrive/Desktop/streamlit_app/videogames.db")


try:
    # Load cleaned CSVs
    games = pd.read_csv('C:\\Users\\ruchi\\OneDrive\\Desktop\\streamlit_app\\cleaned_games.csv')
    vgsales = pd.read_csv('C:\\Users\\ruchi\\OneDrive\\Desktop\\streamlit_app\\cleaned_sales.csv')

    # Insert data into MySQL tables
    games.to_sql('games', con=engine, if_exists='append', index=False)
    vgsales.to_sql('vgsales', con=engine, if_exists='append', index=False)

    print("Data loaded successfully!")

except Exception as e:
    print("Error loading data:", e)
