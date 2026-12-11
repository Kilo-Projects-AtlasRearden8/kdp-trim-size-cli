"""KDP print trim size and spine width calculations.

All spine factors are the per-page thicknesses Amazon KDP publishes for
paperback interiors (inches per page). Spine width = page count x factor,
rounded up to the nearest 0.001 inch, matching KDP cover calculations.
"""

from __future__ import annotations

import math

# inches per page, per KDP documentation
PAPER_FACTORS: dict[str, float] = {
    "white": 0.002252,
    "cream": 0.0025,
    "groundwood": 0.00235,
    "standard_color": 0.002252,
    "premium_color": 0.002347,
}

PAPER_LABELS: dict[str, str] = {
    "white": "White paper (black ink / standard color)",
    "cream": "Cream paper (black ink)",
    "groundwood": "Groundwood paper (black ink, Amazon.com)",
    "standard_color": "Standard color (white paper)",
    "premium_color": "Premium color (white paper)",
}

MIN_PAGES = 24
BLEED_IN = 0.125  # KDP requires 0.125 inch bleed on each side

# Common KDP paperback trim sizes (width x height, inches). Page ranges are
# approximate KDP guidance for black ink on white paper and vary by paper.
TRIM_SIZES: dict[str, dict] = {
    "5x8": {"width": 5.0, "height": 8.0, "min_pages": 24, "max_pages": 828},
    "5.25x8": {"width": 5.25, "height": 8.0, "min_pages": 24, "max_pages": 828},
    "5.5x8.5": {"width": 5.5, "height": 8.5, "min_pages": 24, "max_pages": 828},
    "6x9": {"width": 6.0, "height": 9.0, "min_pages": 24, "max_pages": 828},
    "6.14x9.21": {"width": 6.14, "height": 9.21, "min_pages": 24, "max_pages": 828},
    "7x10": {"width": 7.0, "height": 10.0, "min_pages": 24, "max_pages": 828},
    "8x10": {"width": 8.0, "height": 10.0, "min_pages": 24, "max_pages": 828},
    "8.25x8.25": {"width": 8.25, "height": 8.25, "min_pages": 24, "max_pages": 828},
    "8.5x8.5": {"width": 8.5, "height": 8.5, "min_pages": 24, "max_pages": 828},
    "8.5x11": {"width": 8.5, "height": 11.0, "min_pages": 24, "max_pages": 828},
}


def validate_pages(page_count: int) -> int:
    if not isinstance(page_count, int) or isinstance(page_count, bool):
        raise TypeError("page count must be an integer")
    if page_count < MIN_PAGES:
        raise ValueError(f"page count must be at least {MIN_PAGES}")
    return page_count


def validate_paper(paper: str) -> str:
    key = paper.strip().lower().replace("-", "_")
    if key not in PAPER_FACTORS:
        raise ValueError(
            f"unknown paper '{paper}'. Choose from: {', '.join(sorted(PAPER_FACTORS))}"
        )
    return key


def spine_width_inches(page_count: int, paper: str) -> float:
    """Spine width in inches, rounded up to the nearest 0.001 inch."""
    validate_pages(page_count)
    key = validate_paper(paper)
    raw = page_count * PAPER_FACTORS[key]
    cleaned = round(raw, 6)
    return round(math.ceil(cleaned * 1000) / 1000, 3)


def spine_width_mm(page_count: int, paper: str) -> float:
    return spine_width_inches(page_count, paper) * 25.4


def cover_dimensions(
    trim_width: float, trim_height: float, spine_width_in: float
) -> dict[str, float]:
    """Full cover file dimensions including KDP bleed (0.125 in per side)."""
    cover_width = trim_width * 2 + spine_width_in + 2 * BLEED_IN
    cover_height = trim_height + 2 * BLEED_IN
    return {
        "cover_width_in": round(cover_width, 3),
        "cover_height_in": round(cover_height, 3),
        "cover_width_mm": round(cover_width * 25.4, 1),
        "cover_height_mm": round(cover_height * 25.4, 1),
    }


def spine_allows_text(page_count: int) -> bool:
    """KDP only prints spine text on books with more than 79 pages."""
    validate_pages(page_count)
    return page_count > 79
