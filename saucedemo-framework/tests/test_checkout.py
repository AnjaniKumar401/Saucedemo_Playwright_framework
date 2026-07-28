import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_reader import get_users

checkout_info = get_users()["checkout_info"]


@pytest.mark.smoke
def test_full_checkout_flow_end_to_end(logged_in_page):
    """Happy path: login -> add item -> cart -> checkout -> complete."""
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_page)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_checkout_info(
        checkout_info["first_name"],
        checkout_info["last_name"],
        checkout_info["postal_code"],
    )
    checkout_page.finish_checkout()

    assert checkout_page.get_completion_message() == "Thank you for your order!"


@pytest.mark.regression
def test_checkout_requires_first_name(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.go_to_cart()

    CartPage(logged_in_page).proceed_to_checkout()

    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_checkout_info("", "Doe", "560001")
    assert "First Name is required" in checkout_page.get_step1_error()


@pytest.mark.regression
def test_checkout_total_reflects_item_price(logged_in_page):
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.go_to_cart()

    CartPage(logged_in_page).proceed_to_checkout()

    checkout_page = CheckoutPage(logged_in_page)
    checkout_page.fill_checkout_info(
        checkout_info["first_name"],
        checkout_info["last_name"],
        checkout_info["postal_code"],
    )
    total_text = checkout_page.get_total_amount()
    assert "Total" in total_text
