import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


def test_sort_products_by_name_ascending(page):
    """Check the product list after selecting the A–Z sort option.
    Precondition: the home page has loaded the product grid.
    Expected: the displayed product names are in ascending order.
    """
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()

    home.sort_by("name,asc")
    expect(home.sort_select).to_have_value("name,asc")
    expect(home.sorting_completed).to_be_attached()
    displayed_names = [name.strip() for name in home.product_names.all_inner_texts()]

    assert len(displayed_names) >= 2, "Expected at least two products in the grid"
    assert displayed_names == sorted(displayed_names, key=str.casefold), displayed_names
