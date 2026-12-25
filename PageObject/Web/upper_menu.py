import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import Verifications


class UpperMenuConstants:
    HOME = 'Home'
    SEARCH = 'Search'
    HELP = 'Help'
    PROFILE = 'Profile'


class UpperMenuElements:
    HOME = (By.CSS_SELECTOR, f"a[title='{UpperMenuConstants.HOME}']")
    SEARCH = (By.XPATH, f"//header//button[contains(., '{UpperMenuConstants.SEARCH}')]")
    QUICK_ADD = (By.CSS_SELECTOR, "[data-testid='data-testid Quick add button']")
    HELP = (By.CSS_SELECTOR, f"button[aria-label='{UpperMenuConstants.HELP}']")
    PROFILE = (By.CSS_SELECTOR, f"button[aria-label='{UpperMenuConstants.PROFILE}']")

    def __init__(self, driver):
        self.driver = driver

    def get_home(self):
        return self.driver.find_element(*self.HOME)

    def get_search(self):
        return self.driver.find_element(*self.SEARCH)

    def get_quick_add(self):
        return self.driver.find_element(*self.QUICK_ADD)

    def get_help(self):
        return self.driver.find_element(*self.HELP)

    def get_profile(self):
        return self.driver.find_element(*self.PROFILE)


class UpperMenuFlows:
    # Verify Menu Buttons Flow Soft Using smart-assertions
    @staticmethod
    @allure.step("Verify displayed upper menu buttons using smart assertions flow")
    def verify_menu_buttons_flow_smart_assertions():
        elems = [page.web_upper_menu.get_home(),
                 page.web_upper_menu.get_search(),
                 page.web_upper_menu.get_quick_add(),
                 page.web_upper_menu.get_help(),
                 page.web_upper_menu.get_profile()]
        Verifications.soft_assert(elems)

    # Verify Menu Buttons Flow Soft Using My Implementation
    @staticmethod
    @allure.step("Verify displayed upper menu buttons using my implementation flow")
    def verify_menu_buttons_flow():
        elems = [page.web_upper_menu.get_home(),
                 page.web_upper_menu.get_search(),
                 page.web_upper_menu.get_quick_add(),
                 page.web_upper_menu.get_help(),
                 page.web_upper_menu.get_profile()]
        Verifications.soft_displayed(elems)
