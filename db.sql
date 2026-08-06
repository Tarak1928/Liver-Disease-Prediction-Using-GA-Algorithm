CREATE DATABASE liver_ai;

USE liver_ai;

DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100),
    username VARCHAR(50) UNIQUE,
    email VARCHAR(100),
    phone VARCHAR(15),
    gender VARCHAR(10),
    age INT,
    PASSWORD VARCHAR(100
);

CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    image_path VARCHAR(255),
    prediction VARCHAR(100),
    confidence FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
