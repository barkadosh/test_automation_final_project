import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.web as page
from PageObject.base_page import UiActions, Verifications
from utilities.common_ops import get_data, retry_when_stale, wait_for_element_text
from utilities.enums import For


class NewDashboardConstants:
    DASHBOARD_NAME = get_data('dashboard_name')
    PANEL_TITLE = 'Test'
    PANEL_DESCRIPTION = 'This is a test dashboard'
    LINK_TITLE = 'Test Link'
    LINK_URL = 'https://noc.co.il/'
    TIME_ZONE = 'Browser'
    SLIDER_OFFSET = 100  # pixels


class NewDashboardElements:
    CUSTOM_GRID = (By.XPATH, "//button[.='Custom grid']")
    NEW_PANEL = (By.CSS_SELECTOR, "[data-testid='data-testid sidebar add new panel']")
    CONFIGURE_PANEL = (By.CSS_SELECTOR, "[data-testid='data-testid UnconfiguredPanel action-button configure']")
    # Edit panel
    ALL_VISUALIZATIONS = (By.CSS_SELECTOR, "[data-testid='data-testid Tab Visualizations']")
    TIME_SERIES = (By.CSS_SELECTOR, "[data-testid='data-testid Plugin visualization item Time series']")
    PANEL_TITLE = (By.ID, "panel-frame-options-title")
    PANEL_DESCRIPTION = (By.ID, "panel-frame-options-description")
    PANEL_LINKS = (By.CSS_SELECTOR, "[data-testid='data-testid Options group Panel links toggle']")
    ADD_LINK = (By.XPATH, "//button[contains(., 'Add link')]")
    LINK_TITLE = (By.XPATH, "(//*[@role='dialog']//*[@role='textbox'])[1]")
    LINK_URL = (By.XPATH, "(//*[@role='dialog']//*[@role='textbox'])[2]")
    SAVE_LINK = (By.XPATH, "//*[@role='dialog']//button[.='Save']")
    TABLE_MODE = (By.CSS_SELECTOR, "input[name='legend.displayMode'][title='Table']")
    PLACEMENT_RIGHT = (By.CSS_SELECTOR, "input[name='legend.placement'][title='Right']")
    TIME_ZONE = (By.ID, "timezone")
    BROWSER_TIME = (By.XPATH, "//*[@data-testid='data-testid Select option' and contains(., 'Browser Time')]")
    LINE_WIDTH_SLIDER = (By.CSS_SELECTOR, "[role='slider'][aria-label='Line width']")
    FILL_OPACITY_SLIDER = (By.CSS_SELECTOR, "[role='slider'][aria-label='Fill opacity']")
    BACK_TO_DASHBOARD = (By.CSS_SELECTOR, "[data-testid='data-testid Back to dashboard button']")
    # Save dashboard
    SAVE_DASHBOARD = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard button']")
    DASHBOARD_NAME_FIELD = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard title field']")
    SAVE_NEW_DASHBOARD = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard drawer button']")
    # Saved dashboard
    DASHBOARD_NAME = (By.XPATH, "(//header//*[contains(@data-testid, 'breadcrumb')])[last()]")
    DASHBOARD_TITLE = (By.CSS_SELECTOR, "[data-testid^='data-testid Panel header'] h2")

    def __init__(self, driver):
        self.driver = driver

    def get_custom_grid(self):
        return self.driver.find_element(*self.CUSTOM_GRID)

    def get_new_panel(self):
        return self.driver.find_element(*self.NEW_PANEL)

    def get_configure_panel(self):
        return self.driver.find_element(*self.CONFIGURE_PANEL)

    def get_all_visualizations(self):
        return self.driver.find_element(*self.ALL_VISUALIZATIONS)

    def get_time_series(self):
        return self.driver.find_element(*self.TIME_SERIES)

    def get_panel_title(self):
        return self.driver.find_element(*self.PANEL_TITLE)

    def get_panel_description(self):
        return self.driver.find_element(*self.PANEL_DESCRIPTION)

    def get_panel_links(self):
        return self.driver.find_element(*self.PANEL_LINKS)

    def get_add_link(self):
        return self.driver.find_element(*self.ADD_LINK)

    def get_link_title(self):
        return self.driver.find_element(*self.LINK_TITLE)

    def get_link_url(self):
        return self.driver.find_element(*self.LINK_URL)

    def get_save_link(self):
        return self.driver.find_element(*self.SAVE_LINK)

    def get_table_mode(self):
        return self.driver.find_element(*self.TABLE_MODE)

    def get_placement_right(self):
        return self.driver.find_element(*self.PLACEMENT_RIGHT)

    def get_time_zone(self):
        return self.driver.find_element(*self.TIME_ZONE)

    def get_browser_time(self):
        return self.driver.find_element(*self.BROWSER_TIME)

    def get_line_width_slider(self):
        return self.driver.find_element(*self.LINE_WIDTH_SLIDER)

    def get_fill_opacity_slider(self):
        return self.driver.find_element(*self.FILL_OPACITY_SLIDER)

    def get_back_to_dashboard(self):
        return self.driver.find_element(*self.BACK_TO_DASHBOARD)

    def get_save_dashboard(self):
        return self.driver.find_element(*self.SAVE_DASHBOARD)

    def get_dashboard_name_field(self):
        return self.driver.find_element(*self.DASHBOARD_NAME_FIELD)

    def get_save_new_dashboard(self):
        return self.driver.find_element(*self.SAVE_NEW_DASHBOARD)

    def get_dashboard_title(self):
        return self.driver.find_element(*self.DASHBOARD_TITLE)

    def get_dashboard_name(self):
        return self.driver.find_element(*self.DASHBOARD_NAME)


class NewDashboardFlows:
    @staticmethod
    @allure.step("Add settings and create new panel dashboard")
    def create_dashboard_changed_settings():
        new_page = page.web_dashboards_new_dashboard_page
        # Grafana draws the dashboard again after each of these clicks, and the next button can be replaced meanwhile
        retry_when_stale(lambda: UiActions.click(new_page.get_custom_grid()))
        retry_when_stale(lambda: UiActions.click(new_page.get_new_panel()))
        retry_when_stale(lambda: UiActions.click(new_page.get_configure_panel()))
        retry_when_stale(lambda: UiActions.click(new_page.get_all_visualizations()))
        retry_when_stale(lambda: UiActions.click(new_page.get_time_series()))
        UiActions.replace_text(new_page.get_panel_title(), NewDashboardConstants.PANEL_TITLE)
        UiActions.update_text(new_page.get_panel_description(), NewDashboardConstants.PANEL_DESCRIPTION)
        UiActions.click(new_page.get_panel_links())
        UiActions.click(new_page.get_add_link())
        UiActions.click(new_page.get_link_title())
        UiActions.update_text(new_page.get_link_title(), NewDashboardConstants.LINK_TITLE)
        UiActions.click(new_page.get_link_url())
        UiActions.update_text(new_page.get_link_url(), NewDashboardConstants.LINK_URL)
        UiActions.click(new_page.get_save_link())
        UiActions.click(new_page.get_table_mode())
        UiActions.click(new_page.get_placement_right())
        UiActions.update_text(new_page.get_time_zone(), NewDashboardConstants.TIME_ZONE)
        UiActions.click(new_page.get_browser_time())
        UiActions.scroll_to_element(new_page.get_line_width_slider())
        UiActions.drag_element_by_coordinates(new_page.get_line_width_slider(), NewDashboardConstants.SLIDER_OFFSET, 0)
        UiActions.scroll_to_element(new_page.get_fill_opacity_slider())
        UiActions.drag_element_by_coordinates(new_page.get_fill_opacity_slider(), NewDashboardConstants.SLIDER_OFFSET, 0)
        retry_when_stale(lambda: UiActions.click(new_page.get_back_to_dashboard()))
        retry_when_stale(lambda: UiActions.click(new_page.get_save_dashboard()))
        UiActions.replace_text(new_page.get_dashboard_name_field(), NewDashboardConstants.DASHBOARD_NAME)
        UiActions.click(new_page.get_save_new_dashboard())

    @staticmethod
    @allure.step("Verify the new dashboard was created by name and title")
    def verify_new_dashboard():
        wait_for_element_text(For.ELEMENT_TEXT_PRESENT, NewDashboardElements.DASHBOARD_NAME,
                              NewDashboardConstants.DASHBOARD_NAME)
        actual_name = page.web_dashboards_new_dashboard_page.get_dashboard_name().text
        Verifications.verify_equals(actual_name, NewDashboardConstants.DASHBOARD_NAME)
        actual_title = page.web_dashboards_new_dashboard_page.get_dashboard_title().text
        Verifications.verify_equals(actual_title, NewDashboardConstants.PANEL_TITLE)
