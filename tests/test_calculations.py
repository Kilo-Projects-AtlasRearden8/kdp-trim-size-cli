"""Tests for KDP spine width and cover calculations."""

from kdp_trim import calculations


def test_white_paper_300_pages():
    assert calculations.spine_width_inches(300, "white") == 0.676


def test_cream_paper_300_pages():
    assert calculations.spine_width_inches(300, "cream") == 0.75


def test_premium_color_300_pages():
    assert calculations.spine_width_inches(300, "premium_color") == 0.705


def test_groundwood_300_pages():
    assert calculations.spine_width_inches(300, "groundwood") == 0.705


def test_standard_color_matches_white():
    assert calculations.spine_width_inches(300, "standard_color") == calculations.spine_width_inches(300, "white")


def test_rounds_up_to_thousandth():
    # 24 pages x 0.002252 = 0.054048 -> rounds up to 0.055
    assert calculations.spine_width_inches(24, "white") == 0.055


def test_mm_conversion():
    assert calculations.spine_width_mm(300, "white") == 0.676 * 25.4


def test_minimum_page_count():
    try:
        calculations.spine_width_inches(23, "white")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError below 24 pages")


def test_unknown_paper():
    try:
        calculations.spine_width_inches(100, "parchment")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for unknown paper")


def test_paper_aliases_accepted():
    assert calculations.spine_width_inches(100, "White") == calculations.spine_width_inches(100, "white")
    assert calculations.spine_width_inches(100, "standard-color") == calculations.spine_width_inches(100, "standard_color")


def test_cover_dimensions_6x9_300_white():
    dims = calculations.cover_dimensions(6.0, 9.0, calculations.spine_width_inches(300, "white"))
    assert dims["cover_width_in"] == 12.926
    assert dims["cover_height_in"] == 9.25


def test_spine_text_threshold():
    assert calculations.spine_allows_text(79) is False
    assert calculations.spine_allows_text(80) is True
