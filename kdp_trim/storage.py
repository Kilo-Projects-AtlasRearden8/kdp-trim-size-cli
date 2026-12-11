"""Local JSON storage for KDP book projects."""

from __future__ import annotations

import csv
import json
import os
import uuid
from datetime import datetime, timezone

DEFAULT_STORAGE_PATH = "kdp_library.json"


class Library:
    """A small on-disk library of book projects stored as JSON."""

    def __init__(self, path: str = DEFAULT_STORAGE_PATH) -> None:
        self.path = path
        self.books: list[dict] = []
        self._load()

    def _load(self) -> None:
        if not os.path.exists(self.path):
            self.books = []
            return
        with open(self.path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        if isinstance(data, dict) and isinstance(data.get("books"), list):
            self.books = data["books"]
        elif isinstance(data, list):
            self.books = data
        else:
            self.books = []

    def save(self) -> None:
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump({"books": self.books}, handle, indent=2)
            handle.write("\n")

    def _now(self) -> str:
        return datetime.now(timezone.utc).isoformat()

    def add(
        self,
        title: str,
        pages: int,
        paper: str,
        trim_width: float,
        trim_height: float,
    ) -> dict:
        from .calculations import spine_width_inches

        book = {
            "id": str(uuid.uuid4()),
            "title": title.strip(),
            "pages": pages,
            "paper": paper,
            "trim_width_in": trim_width,
            "trim_height_in": trim_height,
            "spine_width_in": spine_width_inches(pages, paper),
            "created_at": self._now(),
            "updated_at": self._now(),
        }
        self.books.append(book)
        self.save()
        return book

    def list_books(self) -> list[dict]:
        return list(self.books)

    def get(self, book_id: str) -> dict | None:
        for book in self.books:
            if book.get("id") == book_id:
                return book
        return None

    def remove(self, book_id: str) -> bool:
        for index, book in enumerate(self.books):
            if book.get("id") == book_id:
                del self.books[index]
                self.save()
                return True
        return False

    def export_csv(self, path: str) -> str:
        fields = [
            "id",
            "title",
            "pages",
            "paper",
            "trim_width_in",
            "trim_height_in",
            "spine_width_in",
            "created_at",
            "updated_at",
        ]
        with open(path, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            for book in self.books:
                writer.writerow({field: book.get(field, "") for field in fields})
        return path
