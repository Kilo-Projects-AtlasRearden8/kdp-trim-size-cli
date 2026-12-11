"""Tests for the command line interface."""

import os

from kdp_trim.cli import main


def run(args, tmp_path, monkeypatch):
    storage = str(tmp_path / "kdp_library.json")
    full = ["--storage", storage] + args
    return main(full)


def test_spine_output(capsys, tmp_path, monkeypatch):
    code = main(["--storage", str(tmp_path / "x.json"), "spine", "300", "white"])
    assert code == 0
    out = capsys.readouterr().out
    assert "0.676 in" in out
    assert "17.2 mm" in out or "17.1 mm" in out


def test_cover_output(capsys, tmp_path, monkeypatch):
    code = main(["--storage", str(tmp_path / "x.json"), "cover", "6x9", "300", "white"])
    assert code == 0
    out = capsys.readouterr().out
    assert "12.926 x 9.25 in" in out


def test_sizes_output(capsys, tmp_path, monkeypatch):
    code = main(["--storage", str(tmp_path / "x.json"), "sizes"])
    assert code == 0
    out = capsys.readouterr().out
    assert "6x9: 6.0 x 9.0 in" in out


def test_add_list_export_roundtrip(capsys, tmp_path, monkeypatch):
    storage = str(tmp_path / "books.json")
    out_csv = str(tmp_path / "books.csv")

    code = main(["--storage", storage, "add", "The Massive AI Manual", "300", "white", "6x9"])
    assert code == 0

    code = main(["--storage", storage, "list"])
    assert code == 0
    out = capsys.readouterr().out
    assert "The Massive AI Manual" in out
    assert "0.676 in" in out

    code = main(["--storage", storage, "export", out_csv])
    assert code == 0
    assert os.path.exists(out_csv)


def test_unknown_trim_and_paper(capsys, tmp_path, monkeypatch):
    code = main(["--storage", str(tmp_path / "x.json"), "cover", "99x99", "300", "white"])
    assert code == 1

    code = main(["--storage", str(tmp_path / "x.json"), "spine", "100", "parchment"])
    assert code == 1


def test_too_few_pages(capsys, tmp_path, monkeypatch):
    code = main(["--storage", str(tmp_path / "x.json"), "spine", "10", "white"])
    assert code == 1
