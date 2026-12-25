import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import UiActions
from PageObject.Web.side_menu_nav import SideMenuFlows


class DashboardsPopupConstants:
    NEW_BUTTON_ID = 'data-testid CreateNewButton New button'
    NEW_DASHBOARD_ID = 'data-testid CreateNewButton New dashboard link'


class DashboardsPopupElements:
    NEW_BUTTON = (By.CSS_SELECTOR, f"[data-testid='{DashboardsPopupConstants.NEW_BUTTON_ID}']")
    NEW_DASHBOARD = (By.CSS_SELECTOR, f"[data-testid='{DashboardsPopupConstants.NEW_DASHBOARD_ID}']")

    def __init__(self, driver):
        self.driver = driver

    def get_new_button(self):
        return self.driver.find_element(*self.NEW_BUTTON)

    def get_new_dashboard(self):
        return self.driver.find_element(*self.NEW_DASHBOARD)


class DashboardsPopupFlows:
    @staticmethod
    @allure.step("Open create dashboard page")
    def open_create_dashboard_page():
        SideMenuFlows.open_brows_dashboards_page()
        UiActions.click(page.web_dashboards_popups_menus.get_new_button())
        UiActions.click(page.web_dashboards_popups_menus.get_new_dashboard())
