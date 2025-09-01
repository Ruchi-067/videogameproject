

CREATE DATABASE video_game_analytics;
USE video_game_analytics;

CREATE TABLE games (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    rating FLOAT,
    genres VARCHAR(255),
    plays INT,
    backlogs INT,
    wishlist INT,
    release_date DATE,
    platform VARCHAR(100),
    team VARCHAR(255)
);

CREATE TABLE vgsales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    platform VARCHAR(100),
    year INT,
    genre VARCHAR(100),
    publisher VARCHAR(255),
    na_sales FLOAT,
    eu_sales FLOAT,
    jp_sales FLOAT,
    other_sales FLOAT,
    global_sales FLOAT
);