import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.tstdata import valid_user, cart_test_data

@pytest.fixture
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(valid_user["username"], valid_user["password"])

    return driver

def test_add_items_to_cart(logged_in_driver):
    driver = logged_in_driver
    inventory_page = InventoryPage(driver)

    # Add items from the tstdata
    for item in cart_test_data["items"]:
        inventory_page.add_item_to_cart(item)

    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    items_in_cart = cart_page.get_cart_items()

    assert len(items_in_cart) == len(cart_test_data["items"])

def test_checkout_process(logged_in_driver):
    driver = logged_in_driver
    inventory_page = InventoryPage(driver)

    # Add items and go to cart
    for item in cart_test_data["items"]:
        inventory_page.add_item_to_cart(item)
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_info(**cart_test_data["customer"])

    # Validate total price beig displayed
    total_price = checkout_page.get_total_price()
    assert "Total:" in total_price

    # Finish checkout
    checkout_page.finish_checkout()
    success_message = checkout_page.get_success_message()

    assert success_message == "Thank you for your order!"