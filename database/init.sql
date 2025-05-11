-- create database
CREATE DATABASE fastapi_db


-- init.sql
CREATE TABLE items (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name VARCHAR(255),
    description TEXT
);

INSERT INTO items (name, description) VALUES
('Item 1', 'Descripción del Item 1'),
( 'Item 2', 'Descripción del Item 2');