import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import UiActions


class SideMenuConstants:
    NAV_ITEM = "a[data-testid='data-testid Nav menu item']"


class SideMenuElements:
    BOOKMARKS_NAV = (By.CSS_SELECTOR, SideMenuConstants.NAV_ITEM + "[href='/bookmarks']")
    STARRED_NAV = (By.CSS_SELECTOR, SideMenuConstants.NAV_ITEM + "[href='/dashboards?starred']")
    DASHBOARDS_NAV = (By.CSS_SELECTOR, SideMenuConstants.NAV_ITEM + "[href='/dashboards']")
    EXPLORE_NAV = (By.CSS_SELECTOR, SideMenuConstants.NAV_ITEM + "[href='/explore']")
    ALERTING_NAV = (By.CSS_SELECTOR, SideMenuConstants.NAV_ITEM + "[href='/alerting']")
    CONNECTIONS_NAV = (By.CSS_SELECTOR, SideMenuConstants.NAV_ITEM + "[href='/connections']")
    ADMINISTRATION_NAV = (By.CSS_SELECTOR, SideMenuConstants.NAV_ITEM + "[href='/admin']")

    def __init__(self, driver):
        self.driver = driver

    def get_bookmarks_nav(self):
        return self.driver.find_element(*self.BOOKMARKS_NAV)

    def get_starred_nav(self):
        return self.driver.find_element(*self.STARRED_NAV)

    def get_dashboards_nav(self):
        return self.driver.find_element(*self.DASHBOARDS_NAV)

    def get_explore_nav(self):
        return self.driver.find_element(*self.EXPLORE_NAV)

    def get_alerting_nav(self):
        return self.driver.find_element(*self.ALERTING_NAV)

    def get_connections_nav(self):
        return self.driver.find_element(*self.CONNECTIONS_NAV)

    def get_administration_nav(self):
        return self.driver.find_element(*self.ADMINISTRATION_NAV)


class SideMenuFlows:
    @staticmethod
    @allure.step("Open Administration page")
    def open_administration_page():
        UiActions.click(page.web_side_menu_nav.get_administration_nav())

    @staticmethod
    @allure.step("Open Browse page")
    def open_brows_dashboards_page():
        UiActions.click(page.web_side_menu_nav.get_dashboards_nav())

    @staticmethod
    @allure.step("Open Starred page")
    def open_starred_page():
        UiActions.click(page.web_side_menu_nav.get_starred_nav())
