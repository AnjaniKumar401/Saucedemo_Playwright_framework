import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.smoke
def test_cart_shows_added_item(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)
    assert "Sauce Labs Bike Light" in cart_page.get_cart_item_names()


@pytest.mark.regression
def test_remove_item_from_cart(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Bolt T-Shirt")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)
    assert cart_page.get_cart_item_count() == 1

    cart_page.remove_item_by_name("Sauce Labs Bolt T-Shirt")
    assert cart_page.get_cart_item_count() == 0


@pytest.mark.sanity
def test_continue_shopping_returns_to_inventory(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)
    cart_page.continue_shopping()

    assert inventory_page.is_loaded()
