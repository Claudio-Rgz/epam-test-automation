from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.title = (By.CLASS_NAME, "title")
        self.inventory_container = (By.ID, "inventory_container")
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")


    def get_title_text(self):
        return self.driver.find_element(*self.title).text

    def is_inventory_loaded(self):
        return self.driver.find_element(*self.inventory_container).is_displayed()
    
    def add_item_to_cart(self, item_name):
        add_button = self.driver.find_element(By.XPATH, f"//div[text()='{item_name}']/ancestor::div[@class='inventory_item']//button")
        add_button.click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_icon).click()