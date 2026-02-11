import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.tstdata import valid_user, invalid_users


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(valid_user["username"], valid_user["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_inventory_loaded()
    assert inventory_page.get_title_text() == "Products"

@pytest.mark.parametrize("user", invalid_users)
def test_invalid_login(driver, user):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(user["username"], user["password"])

    error_message = login_page.get_error_message()
    assert "Epic sadface" in error_message