def load_data_to_mysql(games_path, sales_path, root, ruchi17, localhost, video_game_analysis):
    engine = create_engine('mysql+mysqlconnector://{root}:{ruchi17}@{localhost}//{video_game_analysis}')