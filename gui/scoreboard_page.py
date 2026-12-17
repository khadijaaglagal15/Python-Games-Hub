"""History of finished games."""

from tkinter import ttk


class ScoreboardPage(ttk.Frame):
    def __init__(self, app):
        super().__init__(app)
        ttk.Label(self, text="Scoreboard", style="Title.TLabel").pack(pady=10)
        columns = ("played_at", "game", "score", "result")
        table = ttk.Treeview(self, columns=columns, show="headings")
        for column in columns:
            table.heading(column, text=column.replace("_", " ").title())
            table.column(column, width=150, anchor="center")
        for record in reversed(app.scores.load()):
            table.insert("", "end", values=[record[c] for c in columns])
        table.pack(fill="both", expand=True)
