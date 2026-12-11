"""Command line interface for the KDP trim size and spine width tool."""

from __future__ import annotations

import argparse
import os
import sys

from . import calculations
from .storage import DEFAULT_STORAGE_PATH, Library


def _paper_choices() -> str:
    return ", ".join(sorted(calculations.PAPER_FACTORS))


def _fmt_inches(value: float) -> str:
    return f"{value:.3f} in"


def _fmt_mm(value: float) -> str:
    return f"{value:.1f} mm"


def cmd_spine(args: argparse.Namespace) -> int:
    from .calculations import spine_width_inches, spine_width_mm

    try:
        width = spine_width_inches(args.pages, args.paper)
    except (TypeError, ValueError) as exc:
        print(f"error: {exc}")
        return 1
    print(f"{args.pages} pages on {args.paper} paper:")
    print(f"  spine width: {_fmt_inches(width)} ({_fmt_mm(spine_width_mm(args.pages, args.paper))})")
    if calculations.spine_allows_text(args.pages):
        print("  spine text: allowed (more than 79 pages)")
    else:
        print("  spine text: not printed (79 pages or fewer)")
    return 0


def cmd_cover(args: argparse.Namespace) -> int:
    from .calculations import spine_width_inches, cover_dimensions

    size = calculations.TRIM_SIZES.get(args.trim)
    if size is None:
        print(f"unknown trim size '{args.trim}'. Available: {', '.join(sorted(calculations.TRIM_SIZES))}")
        return 1
    try:
        width = spine_width_inches(args.pages, args.paper)
    except (TypeError, ValueError) as exc:
        print(f"error: {exc}")
        return 1
    dims = cover_dimensions(size["width"], size["height"], width)
    print(f"Trim: {size['width']} x {size['height']} in | pages: {args.pages} | paper: {args.paper}")
    print(f"  spine width: {_fmt_inches(width)}")
    print(f"  cover file: {dims['cover_width_in']} x {dims['cover_height_in']} in ({dims['cover_width_mm']} x {dims['cover_height_mm']} mm)")
    print(f"  includes {calculations.BLEED_IN} in bleed on each side")
    if calculations.spine_allows_text(args.pages):
        print("  spine text: allowed")
    else:
        print("  spine text: not printed (79 pages or fewer)")
    return 0


def cmd_sizes(args: argparse.Namespace) -> int:
    print("Common KDP paperback trim sizes (width x height, inches):")
    for key in sorted(calculations.TRIM_SIZES):
        size = calculations.TRIM_SIZES[key]
        print(f"  {key}: {size['width']} x {size['height']} in")
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    from .calculations import validate_pages, validate_paper, spine_width_inches

    try:
        pages = validate_pages(args.pages)
        paper = validate_paper(args.paper)
    except (TypeError, ValueError) as exc:
        print(f"error: {exc}")
        return 1

    size = calculations.TRIM_SIZES.get(args.trim)
    if size is None:
        print(f"error: unknown trim size '{args.trim}'")
        return 1

    library = Library(args.storage)
    book = library.add(args.title, pages, paper, size["width"], size["height"])
    print(f"added '{book['title']}' ({book['pages']} pages, {book['paper']})")
    print(f"  spine width: {_fmt_inches(book['spine_width_in'])}")
    print(f"  stored in {library.path}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    library = Library(args.storage)
    books = library.list_books()
    if not books:
        print("no book projects stored yet.")
        return 0
    for book in books:
        print(f"{book['id'][:8]}  {book['title']}  {book['pages']}pp  {book['paper']}  "
              f"{book['trim_width_in']}x{book['trim_height_in']}in  "
              f"spine {_fmt_inches(book['spine_width_in'])}")
    return 0


def cmd_remove(args: argparse.Namespace) -> int:
    library = Library(args.storage)
    if library.remove(args.id):
        print(f"removed project {args.id}")
        return 0
    print(f"no project with id {args.id}")
    return 1


def cmd_export(args: argparse.Namespace) -> int:
    library = Library(args.storage)
    library.export_csv(args.out)
    print(f"exported {len(library.list_books())} projects to {args.out}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kdp-trim",
        description="Pick KDP print trim sizes and calculate spine width from page count and paper type.",
    )
    parser.add_argument(
        "--storage",
        default=os.environ.get("KDP_TRIM_STORAGE", DEFAULT_STORAGE_PATH),
        help=f"JSON library file (default: {DEFAULT_STORAGE_PATH})",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p_spine = sub.add_parser("spine", help="calculate spine width for a page count and paper")
    p_spine.add_argument("pages", type=int, help="page count of the finished interior")
    p_spine.add_argument("paper", help=f"paper type ({_paper_choices()})")
    p_spine.set_defaults(func=cmd_spine)

    p_cover = sub.add_parser("cover", help="calculate full cover file dimensions with bleed")
    p_cover.add_argument("trim", help=f"trim size key ({', '.join(sorted(calculations.TRIM_SIZES))})")
    p_cover.add_argument("pages", type=int, help="page count of the finished interior")
    p_cover.add_argument("paper", help=f"paper type ({_paper_choices()})")
    p_cover.set_defaults(func=cmd_cover)

    p_sizes = sub.add_parser("sizes", help="list common KDP trim sizes")
    p_sizes.set_defaults(func=cmd_sizes)

    p_add = sub.add_parser("add", help="save a book project to the local JSON library")
    p_add.add_argument("title", help="book title")
    p_add.add_argument("pages", type=int)
    p_add.add_argument("paper", help=f"paper type ({_paper_choices()})")
    p_add.add_argument("trim", help=f"trim size key ({', '.join(sorted(calculations.TRIM_SIZES))})")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="list stored book projects")
    p_list.set_defaults(func=cmd_list)

    p_remove = sub.add_parser("remove", help="remove a stored book project by id")
    p_remove.add_argument("id", help="project id (shown by list)")
    p_remove.set_defaults(func=cmd_remove)

    p_export = sub.add_parser("export", help="export stored projects to CSV")
    p_export.add_argument("out", help="output CSV path")
    p_export.set_defaults(func=cmd_export)

    return parser


def main(argv: list[str] | None = None) -> int:
    import os

    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
