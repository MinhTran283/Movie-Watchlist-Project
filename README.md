# Movie & Watchlist System

A small database application built with **Python**, **SQLite**, and **Tkinter** for managing users, movies, and personal watchlists.

This project was created for a **Relational Databases and SQL** course, where the final task is to build an application that uses a database and explain the code and design. :contentReference[oaicite:0]{index=0}

---

## Features

- Add users
- Add movies
- Add movies to a user watchlist
- Update watch status
- Add ratings for watched movies
- Remove movies from a watchlist
- View statistics from the database

The project follows the basic **CRUD** model: Create, Read, Update, Delete. :contentReference[oaicite:1]{index=1}

---

## Tech Stack

- **Python**
- **SQLite**
- **Tkinter**

SQLite was chosen because it is lightweight, simple to set up, and suitable for a small course project.

---

## Database Structure

The database contains three tables:

### `users`
Stores user information.

- `id`
- `name`
- `email`

### `movies`
Stores movie information.

- `id`
- `title`
- `genre`
- `release_year`

### `watchlist`
Connects users and movies.

- `id`
- `user_id`
- `movie_id`
- `status`
- `rating`
- `added_date`

This design uses a **many-to-many relationship** between users and movies, implemented with the `watchlist` junction table. This follows the relational database approach taught in the course. :contentReference[oaicite:2]{index=2}

---

## Database Design Principles

The project follows these basic database design principles:

- similar data is stored in its own table
- one column stores one piece of information
- duplicated data is avoided
- relationships are handled with references instead of storing lists in one column :contentReference[oaicite:3]{index=3}

For example, movies are not stored as a text list inside the `users` table. Instead, the separate `watchlist` table connects users and movies properly.

---

## Data Integrity

The project uses several integrity constraints:

- `PRIMARY KEY`
- `FOREIGN KEY`
- `NOT NULL`
- `UNIQUE`
- `CHECK`
- `DEFAULT` :contentReference[oaicite:4]{index=4} :contentReference[oaicite:5]{index=5} :contentReference[oaicite:6]{index=6}

Examples:

- each email must be unique
- one user cannot add the same movie twice
- `status` must be one of the allowed values
- `rating` must be between 1 and 10
- foreign keys ensure valid references between tables

These constraints help keep the data correct and consistent. :contentReference[oaicite:7]{index=7}

---

## SQL Concepts Used

This project uses important SQL features from the course:

- `CREATE TABLE`
- `INSERT`
- `SELECT`
- `UPDATE`
- `DELETE`
- `JOIN`
- `LEFT JOIN`
- `COUNT`
- `AVG`
- `GROUP BY`
- `ORDER BY` :contentReference[oaicite:8]{index=8} :contentReference[oaicite:9]{index=9}

Example queries include:

- showing a user's watchlist
- counting how many movies each user saved
- calculating average ratings
- finding the most popular movies

---

## Project Structure

```bash
movie_watchlist_project/
│
├── app.py
├── database.py
├── init_db.py
├── movies.db
└── README.md
