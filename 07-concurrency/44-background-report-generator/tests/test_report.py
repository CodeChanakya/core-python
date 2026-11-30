import pytest

from reports.report import PRICES, REGIONS, Report, build_report, rows_for


def test_a_hand_checked_report():
    report = build_report("X", [("pen", 10), ("book", 2), ("pen", 5)])
    assert report == Report("X", orders=3, units=17, revenue=15 * 150 + 2 * 625, top_product="pen")


def test_an_empty_report():
    assert build_report("X", []) == Report("X", 0, 0, 0, None)


def test_a_tie_goes_to_the_name_that_comes_first():
    assert PRICES["pen"] * 30 == PRICES["bag"] * 1
    assert build_report("X", [("pen", 30), ("bag", 1)]).top_product == "bag"


@pytest.mark.parametrize("region", REGIONS)
def test_every_region_has_rows_and_the_same_rows_every_time(region):
    rows = rows_for(region)
    assert rows == rows_for(region)
    assert len(rows) == 20 + 3 * len(region)
    assert all(product in PRICES and 1 <= units <= 13 for product, units in rows)


def test_unknown_region():
    with pytest.raises(ValueError, match="unknown region 'Atlantis'"):
        rows_for("Atlantis")
    with pytest.raises(ValueError, match="unknown region"):
        build_report("Atlantis")


def test_regions_differ():
    assert len({build_report(region) for region in REGIONS}) == len(REGIONS)
