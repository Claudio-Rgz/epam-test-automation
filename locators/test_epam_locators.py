import pytest
from pages.EpamHomepage import EpamHomePage


# Test Case 1
@pytest.mark.parametrize("language, location", [("Python", "All Locations")])
def test_case_1(driver, language, location):
    driver.get("https://www.epam.com/")
    careers = EpamHomePage(driver)

    # Steps
    careers.go_to_careers()
    careers.enter_keyword(language)
    careers.select_location(location)
    careers.select_remote()
    careers.click_find()
    careers.open_latest_listing()

    # Assert result
    title = careers.get_job_title()
    assert language.lower() in title.lower() or language.lower() in driver.page_source.lower()

@pytest.mark.parametrize("search_parameters", ["BLOCKCHAIN", "Cloud", "Automation"])
def test_case_2(driver, search_parameters):
    driver.get("https://www.epam.com/")
    careers = EpamHomePage(driver)

    careers.click_magnifier()
    careers.enter_search_parameters(search_parameters)
    careers.submit_search()
    careers.validate_search_results(search_parameters)
