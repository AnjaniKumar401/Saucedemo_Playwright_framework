import pytest
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_products_page_loads_after_login(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    assert inventory_page.is_loaded()


@pytest.mark.regression
def test_add_single_product_to_cart(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    assert inventory_page.get_cart_count() == 1


@pytest.mark.regression
def test_add_multiple_products_to_cart(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_first_n_products_to_cart(3)
    assert inventory_page.get_cart_count() == 3


@pytest.mark.regression
@pytest.mark.parametrize("sort_option", ["lohi", "hilo"])
def test_sort_by_price(logged_in_page, sort_option):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.sort_by(sort_option)
    prices = inventory_page.get_product_prices()

    expected_order = sorted(prices) if sort_option == "lohi" else sorted(prices, reverse=True)
    assert prices == expected_order


@pytest.mark.sanity
def test_sort_by_name_a_to_z(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.sort_by("az")
    names = inventory_page.get_product_names()
    assert names == sorted(names)
