import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import UiActions, Verifications
from PageObject.Web.server_admin_popup_menu import ServerAdminPopupFlows
from PageObject.Web.side_menu_nav import SideMenuFlows
from utilities.common_ops import get_path, read_csv, wait, wait_for_number_of_elements
from utilities.enums import For


class ServerAdminConstants:
    # Parameters for "TC04: Filter the users list" from test_web.py, imported from Users_CSV File
    USERS_TEST_DATA = [(user, count) for user, count in read_csv(get_path('Users_CSV'))]


class ServerAdminElements:
    SEARCH = (By.CSS_SELECTOR, "input[placeholder^='Search user']")
    NEW_USER = (By.CSS_SELECTOR, "a[href='admin/users/create']")
    USERS_LIST = (By.CSS_SELECTOR, "table>tbody a[title='Edit user']")
    DELETE = (By.XPATH, "//button[contains(., 'Delete user')]")
    CONFIRM_DELETE = (By.CSS_SELECTOR, "[data-testid='data-testid Confirm Modal Danger Button']")
    CLOSE_ALERT = (By.CSS_SELECTOR, "button[aria-label='Close alert']")

    def __init__(self, driver):
        self.driver = driver

    def get_search(self):
        return self.driver.find_element(*self.SEARCH)

    def get_new_user(self):
        return self.driver.find_element(*self.NEW_USER)

    def get_users_list(self):
        return self.driver.find_elements(*self.USERS_LIST)

    def get_delete(self):
        return self.driver.find_element(*self.DELETE)

    def get_confirm_delete(self):
        return self.driver.find_element(*self.CONFIRM_DELETE)

    def get_close_alert(self):
        return self.driver.find_element(*self.CLOSE_ALERT)

    def get_user_by_index(self, index):
        return self.get_users_list()[index]

    def get_user_by_username(self, user):
        return self.driver.find_element(By.XPATH, f"//table//a[@title='Edit user' and .='{user}']")


class ServerAdminFlows:
    @staticmethod
    @allure.step("Go to users page flow")
    def open_users_page():
        SideMenuFlows.open_administration_page()
        ServerAdminPopupFlows.choose_users()
        wait(For.ELEMENT_TO_BE_CLICKABLE, ServerAdminElements.NEW_USER)

    @staticmethod
    @allure.step("Verify numbers of users in users table flow")
    def verify_number_of_users(number):
        if number < 0:
            raise ValueError("Non legal number, please provide number higher or equal to 0")
        # The table is updated a moment after a search or a delete
        wait_for_number_of_elements(page.web_server_admin.get_users_list, number)
        Verifications.verify_number_of_elements(page.web_server_admin.get_users_list(), number)

    @staticmethod
    @allure.step("Search users in users table flow")
    def search_user(search_value):
        UiActions.clear(page.web_server_admin.get_search())
        UiActions.update_text(page.web_server_admin.get_search(), search_value)

    @staticmethod
    @allure.step("Delete users from users table flow")
    def delete_user(by, value):
        if by == 'user':
            UiActions.click(page.web_server_admin.get_user_by_username(value))
        if by == 'index':
            UiActions.click(page.web_server_admin.get_user_by_index(value))
        UiActions.click(page.web_server_admin.get_delete())
        UiActions.click(page.web_server_admin.get_confirm_delete())
        # I added this step because the alert interrupt clicking on the users_list element
        UiActions.click(page.web_server_admin.get_close_alert())
