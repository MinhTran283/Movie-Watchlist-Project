import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

from database import (
    add_user,
    add_movie,
    add_to_watchlist,
    update_watchlist,
    delete_from_watchlist,
    get_users,
    get_movies,
    get_watchlist,
    get_statistics,
)

STATUS_OPTIONS = ["plan_to_watch", "watching", "watched"]


class MovieWatchlistApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Movie & Watchlist System")
        self.root.geometry("1000x650")

        self.build_ui()
        self.refresh_all()

    def build_ui(self) -> None:
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True)

        self.user_tab = ttk.Frame(notebook)
        self.movie_tab = ttk.Frame(notebook)
        self.watchlist_tab = ttk.Frame(notebook)
        self.stats_tab = ttk.Frame(notebook)

        notebook.add(self.user_tab, text="Users")
        notebook.add(self.movie_tab, text="Movies")
        notebook.add(self.watchlist_tab, text="Watchlist")
        notebook.add(self.stats_tab, text="Statistics")

        self.build_users_tab()
        self.build_movies_tab()
        self.build_watchlist_tab()
        self.build_stats_tab()

    def build_users_tab(self) -> None:
        form = ttk.LabelFrame(self.user_tab, text="Add User")
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="Name").grid(row=0, column=0, padx=5, pady=5)
        self.user_name_entry = ttk.Entry(form, width=30)
        self.user_name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form, text="Email").grid(row=1, column=0, padx=5, pady=5)
        self.user_email_entry = ttk.Entry(form, width=30)
        self.user_email_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Button(form, text="Add User", command=self.handle_add_user).grid(row=2, column=0, columnspan=2, pady=10)

        self.users_tree = ttk.Treeview(self.user_tab, columns=("id", "name", "email"), show="headings")
        for col in ("id", "name", "email"):
            self.users_tree.heading(col, text=col.capitalize())
            self.users_tree.column(col, width=200)
        self.users_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def build_movies_tab(self) -> None:
        form = ttk.LabelFrame(self.movie_tab, text="Add Movie")
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="Title").grid(row=0, column=0, padx=5, pady=5)
        self.movie_title_entry = ttk.Entry(form, width=30)
        self.movie_title_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form, text="Genre").grid(row=1, column=0, padx=5, pady=5)
        self.movie_genre_entry = ttk.Entry(form, width=30)
        self.movie_genre_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(form, text="Release Year").grid(row=2, column=0, padx=5, pady=5)
        self.movie_year_entry = ttk.Entry(form, width=30)
        self.movie_year_entry.grid(row=2, column=1, padx=5, pady=5)

        ttk.Button(form, text="Add Movie", command=self.handle_add_movie).grid(row=3, column=0, columnspan=2, pady=10)

        self.movies_tree = ttk.Treeview(self.movie_tab, columns=("id", "title", "genre", "year"), show="headings")
        for col in ("id", "title", "genre", "year"):
            self.movies_tree.heading(col, text=col.capitalize())
            self.movies_tree.column(col, width=180)
        self.movies_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def build_watchlist_tab(self) -> None:
        form = ttk.LabelFrame(self.watchlist_tab, text="Manage Watchlist")
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="User ID").grid(row=0, column=0, padx=5, pady=5)
        self.watch_user_entry = ttk.Entry(form, width=15)
        self.watch_user_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form, text="Movie ID").grid(row=0, column=2, padx=5, pady=5)
        self.watch_movie_entry = ttk.Entry(form, width=15)
        self.watch_movie_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form, text="Status").grid(row=1, column=0, padx=5, pady=5)
        self.watch_status_combo = ttk.Combobox(form, values=STATUS_OPTIONS, state="readonly", width=20)
        self.watch_status_combo.grid(row=1, column=1, padx=5, pady=5)
        self.watch_status_combo.current(0)

        ttk.Label(form, text="Rating").grid(row=1, column=2, padx=5, pady=5)
        self.watch_rating_entry = ttk.Entry(form, width=15)
        self.watch_rating_entry.grid(row=1, column=3, padx=5, pady=5)

        ttk.Button(form, text="Add to Watchlist", command=self.handle_add_watchlist).grid(row=2, column=0, padx=5, pady=10)
        ttk.Button(form, text="Update", command=self.handle_update_watchlist).grid(row=2, column=1, padx=5, pady=10)
        ttk.Button(form, text="Delete", command=self.handle_delete_watchlist).grid(row=2, column=2, padx=5, pady=10)
        ttk.Button(form, text="Refresh", command=self.refresh_watchlist).grid(row=2, column=3, padx=5, pady=10)

        self.watchlist_tree = ttk.Treeview(
            self.watchlist_tab,
            columns=("user", "title", "genre", "status", "rating", "added_date"),
            show="headings"
        )
        for col in ("user", "title", "genre", "status", "rating", "added_date"):
            self.watchlist_tree.heading(col, text=col.capitalize())
            self.watchlist_tree.column(col, width=150)
        self.watchlist_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def build_stats_tab(self) -> None:
        ttk.Button(self.stats_tab, text="Refresh Statistics", command=self.refresh_stats).pack(pady=10)

        self.stats_tree = ttk.Treeview(
            self.stats_tab,
            columns=("title", "saved_count", "avg_rating"),
            show="headings"
        )
        for col in ("title", "saved_count", "avg_rating"):
            self.stats_tree.heading(col, text=col.capitalize())
            self.stats_tree.column(col, width=220)
        self.stats_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def handle_add_user(self) -> None:
        try:
            add_user(self.user_name_entry.get().strip(), self.user_email_entry.get().strip())
            self.refresh_users()
            messagebox.showinfo("Success", "User added successfully.")
        except sqlite3.IntegrityError as e:
            messagebox.showerror("Database Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def handle_add_movie(self) -> None:
        try:
            add_movie(
                self.movie_title_entry.get().strip(),
                self.movie_genre_entry.get().strip(),
                int(self.movie_year_entry.get().strip())
            )
            self.refresh_movies()
            messagebox.showinfo("Success", "Movie added successfully.")
        except sqlite3.IntegrityError as e:
            messagebox.showerror("Database Error", str(e))
        except ValueError:
            messagebox.showerror("Input Error", "Release year must be a number.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def handle_add_watchlist(self) -> None:
        try:
            add_to_watchlist(
                int(self.watch_user_entry.get().strip()),
                int(self.watch_movie_entry.get().strip()),
                self.watch_status_combo.get()
            )
            self.refresh_watchlist()
            self.refresh_stats()
            messagebox.showinfo("Success", "Movie added to watchlist.")
        except sqlite3.IntegrityError as e:
            messagebox.showerror("Database Error", str(e))
        except ValueError:
            messagebox.showerror("Input Error", "User ID and Movie ID must be numbers.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def handle_update_watchlist(self) -> None:
        try:
            rating_text = self.watch_rating_entry.get().strip()
            rating = int(rating_text) if rating_text else None

            update_watchlist(
                int(self.watch_user_entry.get().strip()),
                int(self.watch_movie_entry.get().strip()),
                self.watch_status_combo.get(),
                rating
            )
            self.refresh_watchlist()
            self.refresh_stats()
            messagebox.showinfo("Success", "Watchlist updated.")
        except sqlite3.IntegrityError as e:
            messagebox.showerror("Database Error", str(e))
        except ValueError:
            messagebox.showerror("Input Error", "IDs and rating must be valid numbers.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def handle_delete_watchlist(self) -> None:
        try:
            delete_from_watchlist(
                int(self.watch_user_entry.get().strip()),
                int(self.watch_movie_entry.get().strip())
            )
            self.refresh_watchlist()
            self.refresh_stats()
            messagebox.showinfo("Success", "Entry deleted.")
        except ValueError:
            messagebox.showerror("Input Error", "User ID and Movie ID must be numbers.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def clear_tree(self, tree: ttk.Treeview) -> None:
        for item in tree.get_children():
            tree.delete(item)

    def refresh_users(self) -> None:
        self.clear_tree(self.users_tree)
        for row in get_users():
            self.users_tree.insert("", "end", values=row)

    def refresh_movies(self) -> None:
        self.clear_tree(self.movies_tree)
        for row in get_movies():
            self.movies_tree.insert("", "end", values=row)

    def refresh_watchlist(self) -> None:
        self.clear_tree(self.watchlist_tree)
        for row in get_watchlist():
            self.watchlist_tree.insert("", "end", values=row)

    def refresh_stats(self) -> None:
        self.clear_tree(self.stats_tree)
        for row in get_statistics():
            self.stats_tree.insert("", "end", values=row)

    def refresh_all(self) -> None:
        self.refresh_users()
        self.refresh_movies()
        self.refresh_watchlist()
        self.refresh_stats()


if __name__ == "__main__":
    root = tk.Tk()
    app = MovieWatchlistApp(root)
    root.mainloop()