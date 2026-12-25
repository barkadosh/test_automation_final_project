import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import UiActions


class ServerAdminPopupConstants:
    ACCESS_PATH = '/admin/access'
    USERS_PATH = '/admin/users'


class ServerAdminPopupElements:
    # Cards in the Administration page
    ACCESS_NAV = (By.CSS_SELECTOR, f"main a[href='{ServerAdminPopupConstants.ACCESS_PATH}']")
    USERS_NAV = (By.CSS_SELECTOR, f"main a[href='{ServerAdminPopupConstants.USERS_PATH}']")

    def __init__(self, driver):
        self.driver = driver

    def get_access_nav(self):
        return self.driver.find_element(*self.ACCESS_NAV)

    def get_users_nav(self):
        return self.driver.find_element(*self.USERS_NAV)


class ServerAdminPopupFlows:
    @staticmethod
    @allure.step("Choose the users page in the administration menu")
    def choose_users():
        UiActions.click(page.web_server_admin_popup_menu.get_access_nav())
        UiActions.click(page.web_server_admin_popup_menu.get_users_nav())
