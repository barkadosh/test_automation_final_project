import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import Verifications
from test_cases import conftest as conf
from utilities.common_ops import get_data, wait_for_element_text
from utilities.enums import For


class MainConstants:
    URL = get_data('Url')
    TITLE = 'Welcome to Grafana.'


class MainElements:
    # The headline changes with the time of the day, the constant text is right below it
    MAIN_TITLE = (By.XPATH, "//main//h1/following::*[normalize-space(text())][1]")

    def __init__(self, driver):
        self.driver = driver

    def get_main_title(self):
        return self.driver.find_element(*self.MAIN_TITLE)


class MainFlows:
    @staticmethod
    @allure.step("Go to home page flow")
    def grafana_home():
        conf.driver.get(MainConstants.URL)

    @staticmethod
    @allure.step("Verify Grafana title flow")
    def verify_grafana_title(expected: str):
        # The home page is rendered more than once after the login
        wait_for_element_text(For.ELEMENT_TEXT_PRESENT, MainElements.MAIN_TITLE, expected)
        actual = page.web_main.get_main_title().text
        Verifications.verify_equals(actual, expected)
