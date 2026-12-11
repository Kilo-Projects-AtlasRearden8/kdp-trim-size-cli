# kdp-trim

Choose the right Amazon KDP print trim size and calculate your paperback's spine width from page count and paper type — no guessing, no spreadsheets, no account required.

Built for indie authors who publish paperbacks on KDP and want exact, KDP-published spine math before they upload a cover file. Published by **Asdale Dynamics, LLC** (Indiana, formed October 2026), the LLC of Dylan Asdale — registered nurse turned AI author of *The Massive AI Manual*. Local-first, tested, no API keys, no secrets.

## The problem

When you publish a paperback on Amazon KDP, your cover file needs an exact spine width. Get it wrong and spine text creeps onto the front or back cover, or KDP rejects the file and you pay for another proof copy. KDP publishes the per-page thickness for each paper, but it doesn't give you a calculator, a place to save your projects, or a way to export them. Generic print-on-demand calculators (IngramSpark, Lulu) use their own paper factors, so their numbers are wrong for a KDP book.

## What it does

- Calculates spine width using KDP's exact factors (inches per page):
  - White paper (black ink / standard color): 0.002252
  - Cream paper (black ink): 0.0025
  - Groundwood paper (black ink, Amazon.com): 0.00235
  - Premium color: 0.002347
- Rounds spine width up to the nearest 0.001 inch, matching KDP's cover calculation
- Computes the full cover file dimensions, including KDP's required 0.125 inch bleed
- Lists common KDP paperback trim sizes (5x8, 6x9, 8.5x11, and more)
- Saves your book projects to a local JSON file
- Exports your library to CSV
- Works fully offline; no API keys, no accounts, no personal data collected

## Installation

```bash
git clone <this-repo>
cd kdp-trim-size-cli
pip install -e .
```

This installs the `kdp-trim` command. Or run without installing:

```bash
python3 -m kdp_trim.cli --help
```

## Usage

Copy-paste these commands:

```bash
# 1. See the spine width for a 300-page book on white paper
kdp-trim spine 300 white

# 2. See the spine width for the same book on cream paper (cream is thicker)
kdp-trim spine 300 cream

# 3. Get full cover file dimensions for a 6x9 book, 300 pages, white paper
kdp-trim cover 6x9 300 white

# 4. Get cover dimensions for an 80-page premium color book at 6.14x9.21
kdp-trim cover 6.14x9.21 80 premium_color

# 5. List common KDP trim sizes
kdp-trim sizes

# 6. Save a book project to your local JSON library
kdp-trim add "The Massive AI Manual" 300 white 6x9

# 7. List your stored projects
kdp-trim list

# 8. Export your library to CSV
kdp-trim export my-books.csv

# 9. Remove a project (use the short id shown by `list`)
kdp-trim remove <id>
```

Use `--storage /path/to/library.json` with any command to keep your library somewhere else, or set the `KDP_TRIM_STORAGE` environment variable. The default library file is `kdp_library.json` in your current folder.

## Your first book, step by step

If you've never used a command-line tool before, here's the friendliest path:

1. Install the tool (see Installation above).
2. Run `kdp-trim sizes` to see the common trim sizes and pick one for your book.
3. Run `kdp-trim spine <pages> <paper>` with your page count and paper choice to see the spine width.
4. Run `kdp-trim cover <trim> <pages> <paper>` to get the full cover file dimensions to give to your cover designer or to set up your cover file.
5. Run `kdp-trim add "<title>" <pages> <paper> <trim>` to save the project, and `kdp-trim export my-books.csv` to keep a CSV copy.

That's it. Everything stays on your computer.

## Example output

```
$ kdp-trim spine 300 white
300 pages on white paper:
  spine width: 0.676 in (17.2 mm)
  spine text: allowed (more than 79 pages)

$ kdp-trim cover 6x9 300 white
Trim: 6.0 x 9.0 in | pages: 300 | paper: white
  spine width: 0.676 in
  cover file: 12.926 x 9.25 in (328.3 x 234.9 mm)
  includes 0.125 in bleed on each side
  spine text: allowed
```

## Storage and export

Projects are stored in plain JSON (`kdp_library.json` by default) in your current folder — nothing is sent anywhere. `kdp-trim export books.csv` writes every stored project to CSV with columns: id, title, pages, paper, trim width/height, spine width, and timestamps.

## Testing

```bash
pip install pytest
python3 -m pytest
```

All 23 tests run offline and cover the spine-width math, rounding, cover dimensions, JSON storage round-trips, CSV export, and CLI commands.

## Known limits

- Page-count ranges listed for trim sizes are approximate KDP guidance; actual maximums depend on trim size, ink, and paper.
- This tool covers KDP paperbacks only; it does not support hardcover, IngramSpark, or Lulu paper stocks.
- KDP rounds spine width up to the nearest 0.001 inch; this tool does the same.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

Published by Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical small-business tools. Dylan Asdale, *The Massive AI Manual*, dylanasdale.github.io.
