import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import UiActions
from utilities.common_ops import get_data


class LoginConstants:
    USERNAME = get_data('Username')
    PASSWORD = get_data('Password')
    DEFAULT_PASSWORD = 'admin'


class LoginElements:
    USER_NAME = (By.NAME, "user")
    PASSWORD = (By.NAME, "password")
    SUBMIT = (By.XPATH, "//button[@type='submit']")
    SKIP = (By.CSS_SELECTOR, "[data-testid='data-testid Skip change password button']")

    def __init__(self, driver):
        self.driver = driver

    def get_user_name(self):
        return self.driver.find_element(*self.USER_NAME)

    def get_password(self):
        return self.driver.find_element(*self.PASSWORD)

    def get_submit(self):
        return self.driver.find_element(*self.SUBMIT)

    def get_skip(self):
        return self.driver.find_element(*self.SKIP)


class LoginFlows:
    @staticmethod
    @allure.step("Login to Grafana flow")
    def login_flow(user: str, password: str):
        UiActions.update_text(page.web_login.get_user_name(), user)
        UiActions.update_text(page.web_login.get_password(), password)
        UiActions.click(page.web_login.get_submit())
        # Grafana offers to change the password only when it is the default one
        if password == LoginConstants.DEFAULT_PASSWORD:
            UiActions.click(page.web_login.get_skip())
