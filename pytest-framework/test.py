import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException,
)

USERNAME = 'test2'
PASSWORD = 'test2'

def test_login(logged_in_driver):
    """Test login process"""
    navbar_user = logged_in_driver.find_element(By.ID, value="nameofuser").text.strip()
    assert USERNAME in navbar_user, "Login failed: Username not visible in navbar"


def test_add_highest_priced_monitor(logged_in_driver):
    """Test monitors category, select highest price, add to cart, verify"""
    chrome = logged_in_driver
    wait = WebDriverWait(chrome, 10)

    # Step 1: Click Monitors category
    monitors_button = wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "Monitors")))
    chrome.execute_script("arguments[0].scrollIntoView();", monitors_button)
    monitors_button.click()

    # Step 2: Find product with the highest price 
    wait.until(expected_conditions.presence_of_all_elements_located((By.CLASS_NAME, "card-block")))
    products = chrome.find_elements(By.XPATH, value="//div[@class='card-block']")

    highest_price = 0
    selected_name = " "
    selected_link = None
    end_time = wait._timeout + wait._driver.timeouts.implicit_wait

    while True:
        try:
            wait.until(expected_conditions.presence_of_all_elements_located((By.CLASS_NAME, "card-block")))
            product_cards = chrome.find_elements(By.XPATH, "//div[@class='card-block']")

            for card in product_cards:
                name = card.find_element(By.TAG_NAME, "h4").text.strip()
                price_text = card.find_element(By.TAG_NAME, "h5").text.strip()
                price = int(price_text.replace("$", ""))

                if price > highest_price:
                    highest_price = price
                    selected_name = name
                    selected_link = card.find_element(By.TAG_NAME, "a")

            if selected_link:
                break

        except (StaleElementReferenceException, NoSuchElementException):
            continue


    selected_link.click()

    # Verify product page
    prod_name = wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "name"))).text.strip()
    prod_price = chrome.find_element(By.CLASS_NAME, value="price-container").text.strip().split()[0]
    assert prod_name == selected_name
    assert prod_price == f"${highest_price}"

    # Step 3: Add item to cart
    wait.until(expected_conditions.element_to_be_clickable((By.LINK_TEXT, "Add to cart"))).click()

    # Handle "Item added" notification
    wait.until(expected_conditions.alert_is_present())
    chrome.switch_to.alert.accept()

    # Step 4: Open cart and verify item has been added
    wait.until(expected_conditions.element_to_be_clickable((By.ID, "cartur"))).click()
    wait.until(expected_conditions.presence_of_all_elements_located((By.XPATH, "//tr[@class='success']")))
    cart_product_name = chrome.find_element(By.XPATH, value="//tr[@class='success']/td[2]").text.strip()
    cart_product_price = chrome.find_element(By.XPATH, value="//tr[@class='success']/td[3]").text.strip()

    assert cart_product_name == selected_name
    assert cart_product_price == str(highest_price)