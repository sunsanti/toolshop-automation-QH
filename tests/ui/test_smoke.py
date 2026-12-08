import pytest
from playwright.sync_api import Page, expect

from pages.home_page import HomePage


@pytest.mark.smoke
def test_search_pliers(page: Page):
    home = HomePage(page).open().search("pliers")

    expect(home.search_completed).to_be_attached()
    expect(home.product_names.first).to_be_visible()
    names = home.product_names.all_inner_texts()
    assert names, "no products found"
    assert all("pliers" in name.lower() for name in names), names


@pytest.mark.smoke
def test_add_claw_hammer_to_cart(page: Page):
    product = HomePage(page).open().open_product("Claw Hammer").add_to_cart(3)

    expect(product.cart_quantity).to_have_text("3")
