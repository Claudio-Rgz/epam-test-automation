import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

USERNAME = 'test2'
PASSWORD = 'test2'

@pytest.fixture(scope="session")
def chrome():
    chrome_options = Options()
    chrome_options.add_experimental_option("prefs", {"profile.password_manager_leak_detection": False, 
                                                    "credentials_enable_service": False,
                                                    "profile.password_manager_enabled": False,})

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def logged_in_driver(chrome):
    wait = WebDriverWait(chrome, 10)

    # Navigate to home page and open login
    chrome.get("https://www.demoblaze.com/")
    wait.until(expected_conditions.element_to_be_clickable((By.ID, "login2"))).click()

    # Fill login form
    wait.until(expected_conditions.visibility_of_element_located((By.ID, "loginusername"))).send_keys(USERNAME)
    chrome.find_element(By.ID, "loginpassword").send_keys(PASSWORD)

    # Click the "Log in" button
    chrome.find_element(By.XPATH, "//div[@id='logInModal']//button[text()='Log in']").click()

    # Wait for username to appear in navbar to confirm login
    wait.until(expected_conditions.text_to_be_present_in_element((By.ID, "nameofuser"), USERNAME))

    return chrome