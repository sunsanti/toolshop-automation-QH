import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


# ---------------------------------------------------------------- Listing and search
@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_sort_by_price_orders_products(page, order):
    """Goal: sorting by price.
    Precondition: home page is open with the product list loaded.
    Expected: prices on the first page are sorted in the chosen direction."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.sort_by(order)
    expect(home.sorting_completed).to_be_attached()
    prices = home.prices()
    assert prices == sorted(prices, reverse=order.endswith("desc")), prices


def test_price_slider_lower_max_reloads_cheaper_products(page):
    """Goal: the price slider filters the list (slider situation).
    Precondition: home page is open; right handle moved left 3 steps with the keyboard.
    Expected: the handle shows the new max and no product shown costs more than it."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    new_max = home.lower_max_price(3)
    expect(home.price_slider_max).to_have_attribute("aria-valuenow", str(new_max))
    expect(home.product_names.first).to_be_visible()
    assert all(p <= new_max for p in home.prices()), home.prices()


# ---------------------------------------------------------------- Filter
def test_filter_category_hammer_shows_only_hammers(page):
    """Goal: category filter.
    Precondition: home page is open; category 'Hammer' is ticked.
    Expected: at least one product and every name contains 'hammer'."""
    home = HomePage(page).open().filter_by_category("Hammer")
    expect(home.filter_completed).to_be_attached()
    names = home.product_names.all_inner_texts()
    assert names, "filter returned no products"
    assert all("hammer" in n.lower() for n in names), names
