"""Tests for local JSON library storage."""

import csv
import os

from kdp_trim.storage import Library, DEFAULT_STORAGE_PATH


def test_add_and_list(tmp_path):
    path = tmp_path / "books.json"
    lib = Library(str(path))
    book = lib.add("The Massive AI Manual", 300, "white", 6.0, 9.0)
    assert book["id"]
    assert book["title"] == "The Massive AI Manual"
    assert book["pages"] == 300
    assert book["spine_width_in"] == 0.676
    assert os.path.exists(path)

    books = lib.list_books()
    assert len(books) == 1
    assert books[0]["id"] == book["id"]


def test_persistence_reload(tmp_path):
    path = tmp_path / "books.json"
    lib = Library(str(path))
    lib.add("Book One", 100, "cream", 5.0, 8.0)
    lib.add("Book Two", 200, "white", 6.0, 9.0)

    lib2 = Library(str(path))
    assert len(lib2.list_books()) == 2


def test_get_and_remove(tmp_path):
    path = tmp_path / "books.json"
    lib = Library(str(path))
    book = lib.add("Temp", 50, "white", 6.0, 9.0)
    assert lib.get(book["id"]) is not None
    assert lib.remove(book["id"]) is True
    assert lib.get(book["id"]) is None
    assert lib.remove("missing-id") is False
    assert len(lib.list_books()) == 0


def test_export_csv(tmp_path):
    path = tmp_path / "books.json"
    out = tmp_path / "export.csv"
    lib = Library(str(path))
    lib.add("Export Test", 300, "premium_color", 6.14, 9.21)

    lib.export_csv(str(out))
    assert out.exists()
    with open(out, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    assert len(rows) == 1
    assert rows[0]["title"] == "Export Test"
    assert rows[0]["paper"] == "premium_color"
    assert rows[0]["spine_width_in"] == "0.705"
    assert rows[0]["trim_width_in"] == "6.14"


def test_default_storage_path_constant():
    assert DEFAULT_STORAGE_PATH == "kdp_library.json"
