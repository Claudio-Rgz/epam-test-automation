from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions


class EpamHomePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # Test Case 1 Locators
    careers_link = (By.PARTIAL_LINK_TEXT, "Careers")
    keywords_input = (By.ID, "new_form_job_search-keyword")
    location_dropdown = (By.CLASS_NAME, "select2-selection__rendered")
    remote_checkbox = (By.XPATH, "//*[@id='jobSearchFilterForm']/fieldset/div/p[1]/label")
    find_button = (By.XPATH, "//*[@id='jobSearchFilterForm']/button")
    latest_job = (By.CSS_SELECTOR, "#main > div.content-container.parsys > div:nth-child(2) > section > div.section__wrapper.section--padding-no > div > div > section > ul")
    view_apply_button = (By.CSS_SELECTOR, "a.button--apply")
    job_title = (By.TAG_NAME, "h1")

    # Test Case 2 Locators
    magnifier_icon = (By.CSS_SELECTOR, "button.header-search__button")
    search_input = (By.XPATH, "//*[@id='new_form_search']")
    search_button = (By.CLASS_NAME, "bth-text-layer")
    search_results_links = (By.CSS_SELECTOR, "div.search-results__items")


    def go_to_careers(self):
        self.wait.until(expected_conditions.element_to_be_clickable(self.careers_link)).click()

    def enter_keyword(self, keyword):
        self.wait.until(expected_conditions.presence_of_element_located(self.keywords_input)).send_keys(keyword)

    def select_location(self, location):
        self.wait.until(expected_conditions.element_to_be_clickable(self.location_dropdown)).click()

        option_to_select = (By.XPATH, f"//li[contains(@class,'select2-results__option') and normalize-space()='{location}']")
        option = self.wait.until(expected_conditions.element_to_be_clickable(option_to_select))
        option.click()

    def select_remote(self):
        checkbox = self.wait.until(expected_conditions.element_to_be_clickable(self.remote_checkbox))
        if not checkbox.is_selected():
            checkbox.click()

    def click_find(self):
        self.driver.find_element(*self.find_button).click()

    def open_latest_listing(self):
        first_listing = self.wait.until(expected_conditions.element_to_be_clickable(self.latest_job))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", first_listing)
        first_listing.click()

    def get_job_title(self):
        return self.wait.until(expected_conditions.presence_of_element_located(self.job_title)).text
    
    # Test Case 2 Methods
    def click_magnifier(self):
        self.wait.until(expected_conditions.element_to_be_clickable(self.magnifier_icon)).click()

    def enter_search_parameters(self, search_parameters):
        field = self.wait.until(expected_conditions.visibility_of_element_located(self.search_input))
        field.clear()
        field.send_keys(search_parameters)

    def submit_search(self):
        self.wait.until(expected_conditions.element_to_be_clickable(self.search_button)).click()

    def validate_search_results(self, search_parameters):
        results = self.wait.until(
            expected_conditions.visibility_of_all_elements_located(self.search_results_links)
        )

        self.wait.until(lambda driver: all(result.text.strip() != "" for result in results))

        assert len(results) > 0, "No search results were found."

        for result in results:
            result_text = result.text.lower()
            assert search_parameters.lower() in result_text, \
                f"Result text '{result.text}' does not contain '{search_parameters}'"

        print(f"Successfully validated {len(results)} results for '{search_parameters}'.")