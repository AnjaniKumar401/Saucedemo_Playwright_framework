import pytest
from pages.login_page import LoginPage
from utils.data_reader import get_users

users = get_users()


@pytest.mark.smoke
def test_login_page_loads(page):
    login_page = LoginPage(page).open()
    assert login_page.is_login_button_visible()


@pytest.mark.smoke
@pytest.mark.parametrize("user", users["valid_users"], ids=lambda u: u["label"])
def test_valid_login(page, user):
    login_page = LoginPage(page).open()
    login_page.login(user["username"], user["password"])
    page.wait_for_url("**/inventory.html")
    assert "/inventory.html" in page.url


@pytest.mark.sanity
@pytest.mark.parametrize(
    "user",
    users["invalid_users"],
    ids=lambda u: u["username"] or "empty_credentials",
)
def test_invalid_login_shows_error(page, user):
    login_page = LoginPage(page).open()
    login_page.login(user["username"], user["password"])
    error_message = login_page.get_error_message()
    assert user["expected_error"] in error_message


@pytest.mark.regression
def test_logout_returns_to_login_page(logged_in_page):
    from pages.inventory_page import InventoryPage
    inventory_page = InventoryPage(logged_in_page)
    inventory_page.logout()
    login_page = LoginPage(logged_in_page)
    assert login_page.is_login_button_visible()
