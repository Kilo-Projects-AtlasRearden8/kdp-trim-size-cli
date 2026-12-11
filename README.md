# kdp-trim

Choose Amazon KDP print trim sizes and calculate paperback spine width from page count and paper type. Built for indie authors who publish paperbacks on KDP and want exact, KDP-published spine math without guessing or wrestling with spreadsheets.

Credit: this tool is published by **Asdale Dynamics, LLC** (Indiana, formed October 2026), the LLC of Dylan Asdale, registered nurse turned AI author of *The Massive AI Manual*. Local-first, tested, no API keys, no secrets.

## The problem

KDP cover files need an exact spine width. Get it wrong and spine text creeps onto the front or back cover, or the cover file is rejected and you pay for another proof copy. KDP publishes per-page thickness factors for each paper, but no calculator, no saved projects, and no export. Other print-on-demand calculators (IngramSpark, Lulu) use their own paper factors, so their numbers are wrong for KDP.

## What it does

- Calculates spine width using KDP's exact factors (inches per page):
  - White paper (black ink / standard color): 0.002252
  - Cream paper (black ink): 0.0025
  - Groundwood paper (Amazon.com): 0.00235
  - Premium color: 0.002347
- Rounds spine width up to the nearest 0.001 inch, matching KDP cover calculation
- Computes full cover file dimensions with KDP's 0.125 inch bleed
- Lists common KDP trim sizes (5x8, 6x9, 8.5x11, and more)
- Saves book projects to a local JSON file
- Exports your library to CSV
- Works fully offline; no API keys, no accounts, no personal data collected

## Installation

```bash
git clone <this-repo>
cd kdp-trim-size-cli
pip install -e .
```

Or run directly without installing:

```bash
python3 -m kdp_trim.cli
```

## Usage

Copy-paste these commands:

```bash
# Spine width for a 300-page book on white paper
kdp-trim spine 300 white

# Spine width for a 300-page book on cream paper
kdp-trim spine 300 cream

# Full cover file dimensions for a 6x9 book, 300 pages, white paper
kdp-trim cover 6x9 300 white

# Full cover dimensions for an 80-page premium color book at 6.14x9.21
kdp-trim cover 6.14x9.21 80 premium_color

# List common KDP trim sizes
kdp-trim sizes

# Save a book project to the local JSON library
kdp-trim add "The Massive AI Manual" 300 white 6x9

# List stored projects
kdp-trim list

# Export stored projects to CSV
kdp-trim export my-books.csv

# Remove a project (use the id shown by `list`)
kdp-trim remove <id>
```

Use `--storage /path/to/library.json` with any command to keep your library elsewhere, or set the `KDP_TRIM_STORAGE` environment variable. The default library file is `kdp_library.json` in the current folder.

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

Projects are stored in plain JSON (`kdp_library.json` by default) in your current folder. `kdp-trim export books.csv` writes every stored project to CSV with columns: id, title, pages, paper, trim width/height, spine width, and timestamps.

## Testing

```bash
pip install pytest
python3 -m pytest
```

All tests run offline and exercise the spine-width math, rounding, cover dimensions, JSON storage round-trips, CSV export, and CLI commands.

## Known limits

- Page-count ranges listed for trim sizes are approximate KDP guidance; actual maximums depend on trim size, ink, and paper.
- This tool covers KDP paperbacks only; it does not support hardcover, IngramSpark, or Lulu paper stocks.
- KDP rounds spine width up to the nearest 0.001 inch; this tool does the same.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

Published by Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical small-business tools. Dylan Asdale, *The Massive AI Manual*, dylanasdale.github.io.
