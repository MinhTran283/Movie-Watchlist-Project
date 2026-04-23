import sqlite3
from typing import List, Tuple, Optional

DB_NAME = "movies.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables() -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
    DROP TABLE IF EXISTS watchlist;
    DROP TABLE IF EXISTS users;
    DROP TABLE IF EXISTS movies;

    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    );

    CREATE TABLE movies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        genre TEXT NOT NULL,
        release_year INTEGER NOT NULL CHECK (release_year >= 1888)
    );

    CREATE TABLE watchlist (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        movie_id INTEGER NOT NULL,
        status TEXT NOT NULL CHECK (status IN ('plan_to_watch', 'watching', 'watched')),
        rating INTEGER CHECK (rating BETWEEN 1 AND 10),
        added_date TEXT DEFAULT CURRENT_DATE,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (movie_id) REFERENCES movies(id),
        UNIQUE (user_id, movie_id)
    );
    """)

    conn.commit()
    conn.close()


def insert_sample_data() -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executemany(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        [
            ("Alice", "alice@example.com"),
            ("Bob", "bob@example.com"),
            ("Charlie", "charlie@example.com"),
        ]
    )

    cursor.executemany(
        "INSERT INTO movies (title, genre, release_year) VALUES (?, ?, ?)",
        [
            ("Inception", "Sci-Fi", 2010),
            ("Titanic", "Romance", 1997),
            ("The Dark Knight", "Action", 2008),
            ("Interstellar", "Sci-Fi", 2014),
            ("Avengers: Endgame", "Action", 2019),
        ]
    )

    cursor.executemany(
        "INSERT INTO watchlist (user_id, movie_id, status, rating) VALUES (?, ?, ?, ?)",
        [
            (1, 1, "watched", 9),
            (1, 2, "plan_to_watch", None),
            (2, 1, "watching", None),
            (2, 3, "watched", 10),
            (3, 4, "plan_to_watch", None),
            (3, 5, "watched", 8),
        ]
    )

    conn.commit()
    conn.close()


def add_user(name: str, email: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (name, email)
    )
    conn.commit()
    conn.close()


def add_movie(title: str, genre: str, release_year: int) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO movies (title, genre, release_year) VALUES (?, ?, ?)",
        (title, genre, release_year)
    )
    conn.commit()
    conn.close()


def add_to_watchlist(user_id: int, movie_id: int, status: str) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO watchlist (user_id, movie_id, status)
        VALUES (?, ?, ?)
        """,
        (user_id, movie_id, status)
    )
    conn.commit()
    conn.close()


def update_watchlist(user_id: int, movie_id: int, status: str, rating: Optional[int]) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE watchlist
        SET status = ?, rating = ?
        WHERE user_id = ? AND movie_id = ?
        """,
        (status, rating, user_id, movie_id)
    )
    conn.commit()
    conn.close()


def delete_from_watchlist(user_id: int, movie_id: int) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM watchlist WHERE user_id = ? AND movie_id = ?",
        (user_id, movie_id)
    )
    conn.commit()
    conn.close()


def get_users() -> List[Tuple]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email FROM users ORDER BY name")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_movies() -> List[Tuple]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, genre, release_year FROM movies ORDER BY title")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_watchlist() -> List[Tuple]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT u.name, m.title, m.genre, w.status, w.rating, w.added_date
        FROM watchlist w
        JOIN users u ON w.user_id = u.id
        JOIN movies m ON w.movie_id = m.id
        ORDER BY u.name, m.title
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_statistics() -> List[Tuple]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT m.title, COUNT(w.id) AS saved_count, ROUND(AVG(w.rating), 2) AS avg_rating
        FROM movies m
        LEFT JOIN watchlist w ON m.id = w.movie_id
        GROUP BY m.id, m.title
        ORDER BY saved_count DESC, m.title
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows