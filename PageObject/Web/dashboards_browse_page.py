import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import UiActions, Verifications
from PageObject.Web.side_menu_nav import SideMenuFlows
from test_cases import conftest as conf
from utilities.common_ops import get_data, retry_when_stale, wait_for_number_of_elements, wait_until_gone


class BrowseDashboardsConstants:
    DASHBOARD_NAME = get_data('dashboard_name')
    CONFIRM_DELETE = 'Delete'
    PANEL_OFFSET = 400  # pixels


class BrowseDashboardsElements:
    SEARCH_BAR = (By.CSS_SELECTOR, "[data-testid='data-testid Browse dashboards search input']")
    DASHBOARDS_NAMES = (By.CSS_SELECTOR, "main a[href^='/d/']")
    DELETE_BUTTON = (By.CSS_SELECTOR, "[data-testid='data-testid browse dashboards delete button']")
    CONFIRM_DELETE_INPUT = (By.CSS_SELECTOR, "[data-testid='data-testid Confirm Modal Input']")
    APPROVE_DELETE_BUTTON = (By.CSS_SELECTOR, "[data-testid='data-testid Confirm Modal Danger Button']")
    # dashboard page
    FAVORITE_BUTTON = (By.CSS_SELECTOR, "button[aria-label^='Mark '][aria-label$='as favorite']")
    EDIT_BUTTON = (By.CSS_SELECTOR, "[data-testid='data-testid Edit dashboard button']")
    PANEL_TITLE_BAR = (By.CSS_SELECTOR, "[data-testid^='data-testid Panel header'] h2")
    SAVE_DASHBOARD = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard button']")
    MODAL_SAVE_DASHBOARD = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard drawer button']")

    def __init__(self, driver):
        self.driver = driver

    def get_search_bar(self):
        return self.driver.find_element(*self.SEARCH_BAR)

    def get_dashboards_names(self):
        return self.driver.find_elements(*self.DASHBOARDS_NAMES)

    def get_delete_button(self):
        return self.driver.find_element(*self.DELETE_BUTTON)

    def get_confirm_delete_input(self):
        return self.driver.find_element(*self.CONFIRM_DELETE_INPUT)

    def get_approve_delete_button(self):
        return self.driver.find_element(*self.APPROVE_DELETE_BUTTON)

    def get_favorite_button(self):
        return self.driver.find_element(*self.FAVORITE_BUTTON)

    def get_edit_button(self):
        return self.driver.find_element(*self.EDIT_BUTTON)

    def get_panel_title_bar(self):
        return self.driver.find_element(*self.PANEL_TITLE_BAR)

    def get_save_dashboard(self):
        return self.driver.find_element(*self.SAVE_DASHBOARD)

    def get_modal_save_dashboard(self):
        return self.driver.find_element(*self.MODAL_SAVE_DASHBOARD)

    def get_dashboard_checkbox(self, name):
        return self.driver.find_element(By.CSS_SELECTOR, f"[data-testid='data-testid search row {name}'] label")

    def get_dashboard_by_name(self, name):
        return self.driver.find_element(By.XPATH, f"//main//a[starts-with(@href, '/d/') and .='{name}']")


class BrowseDashboardsFlows:
    # This function search in the dashboard list the expected dashboard and open it,
    # if the dashboard not exist the test fails
    @staticmethod
    @allure.step("Open Dashboard's board")
    def open_a_dashboard_board():
        name = BrowseDashboardsConstants.DASHBOARD_NAME
        retry_when_stale(lambda: UiActions.click(page.web_dashboards_browse_page.get_dashboard_by_name(name)))

    @staticmethod
    @allure.step("Mark dashboard as favorite and verify it appear's in the starred page")
    def favorite_a_dashboard_and_verify():
        UiActions.click(page.web_dashboards_browse_page.get_favorite_button())
        SideMenuFlows.open_starred_page()
        expected = BrowseDashboardsConstants.DASHBOARD_NAME
        retry_when_stale(lambda: Verifications.is_displayed(
            page.web_dashboards_browse_page.get_dashboard_by_name(expected)))

    @staticmethod
    @allure.step("Open a dashboard from the starred dashboards page")
    def open_starred_dashboard():
        SideMenuFlows.open_starred_page()
        BrowseDashboardsFlows.open_a_dashboard_board()

    @staticmethod
    @allure.step("Change dashboard position in page and save")
    def change_dashboard_position():
        browse_page = page.web_dashboards_browse_page
        UiActions.click(browse_page.get_edit_button())
        x_before = browse_page.get_panel_title_bar().rect['x']
        UiActions.drag_element_by_coordinates(browse_page.get_panel_title_bar(), BrowseDashboardsConstants.PANEL_OFFSET, 0)
        UiActions.click(browse_page.get_save_dashboard())
        UiActions.click(browse_page.get_modal_save_dashboard())
        # After the save Grafana offers to edit again
        wait_until_gone(BrowseDashboardsElements.MODAL_SAVE_DASHBOARD)
        conf.driver.refresh()
        x_after = browse_page.get_panel_title_bar().rect['x']
        Verifications.verify_greater(x_after, x_before, 'The panel did not move')

    @staticmethod
    @allure.step("Search and check the checkbox of a dashboard")
    def search_and_check_dashboard():
        name = BrowseDashboardsConstants.DASHBOARD_NAME
        UiActions.update_text(page.web_dashboards_browse_page.get_search_bar(), name)
        retry_when_stale(lambda: UiActions.click(page.web_dashboards_browse_page.get_dashboard_checkbox(name)))

    @staticmethod
    @allure.step("Delete a dashboard")
    def delete_dashboard():
        UiActions.click(page.web_dashboards_browse_page.get_delete_button())
        UiActions.update_text(page.web_dashboards_browse_page.get_confirm_delete_input(), BrowseDashboardsConstants.CONFIRM_DELETE)
        UiActions.click(page.web_dashboards_browse_page.get_approve_delete_button())
        wait_for_number_of_elements(page.web_dashboards_browse_page.get_dashboards_names, 0)
        Verifications.verify_number_of_elements(page.web_dashboards_browse_page.get_dashboards_names(), 0)
