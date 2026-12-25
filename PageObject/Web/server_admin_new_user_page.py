import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import UiActions
from PageObject.Web.server_admin_page import ServerAdminElements
from utilities.common_ops import wait
from utilities.enums import For


class ServerAdminNewUserConstants:
    # name, email, user, password
    FIRST_USER = ('test1', 'test1@gmail.com', 'test1user', '123456')
    SECOND_USER = ('test2', 'test2@gmail.com', 'test2user', '123456')


class ServerAdminNewUserElements:
    NAME = (By.ID, "name-input")
    EMAIL = (By.ID, "email-input")
    USERNAME = (By.ID, "username-input")
    PASSWORD = (By.ID, "password-input")
    CREATE_USER = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver

    def get_name(self):
        return self.driver.find_element(*self.NAME)

    def get_email(self):
        return self.driver.find_element(*self.EMAIL)

    def get_username(self):
        return self.driver.find_element(*self.USERNAME)

    def get_password(self):
        return self.driver.find_element(*self.PASSWORD)

    def get_create_user(self):
        return self.driver.find_element(*self.CREATE_USER)


class ServerAdminNewUserFlows:
    @staticmethod
    @allure.step("Create new users flow")
    def create_user(name, email, user, password):
        UiActions.click(page.web_server_admin.get_new_user())
        UiActions.update_text(page.web_server_admin_new_user.get_name(), name)
        UiActions.update_text(page.web_server_admin_new_user.get_email(), email)
        UiActions.update_text(page.web_server_admin_new_user.get_username(), user)
        UiActions.update_text(page.web_server_admin_new_user.get_password(), password)
        UiActions.click(page.web_server_admin_new_user.get_create_user())
        # Grafana redirects to the page of the new user, leaving before that would bring us back to it
        wait(For.ELEMENT_DISPLAYED, ServerAdminElements.DELETE)
