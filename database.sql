CREATE DATABASE finance_db;

USE finance_db;

CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type VARCHAR(20),
    category VARCHAR(50),
    amount DECIMAL(10,2),
    trans_date DATE
);

CREATE TABLE savings_goal (
    id INT AUTO_INCREMENT PRIMARY KEY,
    goal_amount DECIMAL(10,2)
);