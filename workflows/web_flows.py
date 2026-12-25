import allure

import page_objects.web_objects.main_page as main
import page_objects.web_objects.server_admin_page
import page_objects.web_objects.dashboards_popups_menus
import page_objects.web_objects.dashboards_new_dashboard_page
import page_objects.web_objects.dashboards_browse_page
from extensions.ui_actions import UiActions
import utilities.manage_pages as page
from extensions.verifications import Verifications
from test_cases import conftest as conf
from utilities.common_ops import (wait, wait_for_element_text, retry_when_stale, wait_for_number_of_elements,
                                  wait_until_gone, get_data, get_path, read_csv)
from utilities.enums import For


class WebFlows:

    @staticmethod
    @allure.step("Login to Grafana flow")
    def login_flow(user: str, password: str):
        UiActions.update_text(page.web_login.get_user_name(), user)
        UiActions.update_text(page.web_login.get_password(), password)
        UiActions.click(page.web_login.get_submit())
        UiActions.click(page.web_login.get_skip())

    @staticmethod
    @allure.step("Verify Grafana title flow")
    def verify_grafana_title(expected: str):
        # The home page is rendered more than once after the login
        wait_for_element_text(For.ELEMENT_TEXT_PRESENT, main.main_title, expected)
        actual = page.web_main.get_main_title().text
        Verifications.verify_equals(actual, expected)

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

    ###################### Flows related to creating and managing users ######################
    @staticmethod
    @allure.step("Go to users page flow")
    def open_users_page():
        UiActions.click(page.web_side_menu_nav.get_administration_nav())
        UiActions.click(page.web_server_admin_popup_menu.get_access_nav())
        UiActions.click(page.web_server_admin_popup_menu.get_users_nav())
        wait(For.ELEMENT_TO_BE_CLICKABLE, page_objects.web_objects.server_admin_page.new_user)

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
        wait(For.ELEMENT_DISPLAYED, page_objects.web_objects.server_admin_page.delete)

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
        UiActions.click(page.web_server_admin.confirm_delete())
        # I added this step because the alert interrupt clicking on the users_list element
        UiActions.click(page.web_server_admin.close_alert())

    ###################### Flows related to creating and managing dashboards  ######################
    @staticmethod
    @allure.step("Go to home page flow")
    def grafana_home(self):
        self.driver.get(get_data('Url'))

    @staticmethod
    @allure.step("Open create dashboard page")
    def open_create_dashboard_page():
        UiActions.click(page.web_side_menu_nav.get_dashboards_nav())
        UiActions.click(page.web_dashboards_popups_menus.get_new_button())
        UiActions.click(page.web_dashboards_popups_menus.get_new_dashboard())

    @staticmethod
    @allure.step("Add settings and create new panel dashboard")
    def create_dashboard_changed_settings():
        new_page = page.web_dashboards_new_dashboard_page
        UiActions.click(new_page.get_custom_grid())
        UiActions.click(new_page.get_new_panel())
        UiActions.click(new_page.get_configure_panel())
        UiActions.click(new_page.get_all_visualizations())
        UiActions.click(new_page.get_time_series())
        UiActions.replace_text(new_page.get_panel_title(), 'Test')
        UiActions.update_text(new_page.get_panel_description(), 'This is a test dashboard')
        UiActions.click(new_page.get_panel_links())
        UiActions.click(new_page.get_add_link())
        UiActions.click(new_page.get_link_title())
        UiActions.update_text(new_page.get_link_title(), 'Test Link')
        UiActions.click(new_page.get_link_url())
        UiActions.update_text(new_page.get_link_url(), 'https://noc.co.il/')
        UiActions.click(new_page.get_save_link())
        UiActions.click(new_page.get_table_mode())
        UiActions.click(new_page.get_placement_right())
        UiActions.update_text(new_page.get_time_zone(), 'Browser')
        UiActions.click(new_page.get_browser_time())
        UiActions.scroll_to_element(new_page.get_line_width_slider())
        UiActions.drag_element_by_coordinates(new_page.get_line_width_slider(), 100, 0)
        UiActions.scroll_to_element(new_page.get_fill_opacity_slider())
        UiActions.drag_element_by_coordinates(new_page.get_fill_opacity_slider(), 100, 0)
        UiActions.click(new_page.get_back_to_dashboard())
        UiActions.click(new_page.get_save_dashboard())
        UiActions.replace_text(new_page.get_dashboard_name_field(), get_data("dashboard_name"))
        UiActions.click(new_page.get_save_new_dashboard())

    @staticmethod
    @allure.step("Verify the new dashboard was created by name and title")
    def verify_new_dashboard():
        wait_for_element_text(For.ELEMENT_TEXT_PRESENT, page_objects.web_objects.dashboards_new_dashboard_page
                              .dashboard_name, get_data("dashboard_name"))
        actual_name = page.web_dashboards_new_dashboard_page.get_dashboard_name().text
        Verifications.verify_equals(actual_name, get_data("dashboard_name"))
        actual_title = page.web_dashboards_new_dashboard_page.get_dashboard_title().text
        Verifications.verify_equals(actual_title, 'Test')

    @staticmethod
    @allure.step("Open Browse page")
    def open_brows_dashboards_page():
        UiActions.click(page.web_side_menu_nav.get_dashboards_nav())

    # This function search in the dashboard list the expected dashboard and open it,
    # if the dashboard not exist the test fails
    @staticmethod
    @allure.step("Open Dashboard's board")
    def open_a_dashboard_board():
        name = get_data("dashboard_name")
        retry_when_stale(lambda: UiActions.click(page.web_dashboards_browse_page.get_dashboard_by_name(name)))

    @staticmethod
    @allure.step("Mark dashboard as favorite and verify it appear's in the starred page")
    def favorite_a_dashboard_and_verify():
        UiActions.click(page.web_dashboards_browse_page.get_favorite_button())
        UiActions.click(page.web_side_menu_nav.get_starred_nav())
        expected = get_data("dashboard_name")
        retry_when_stale(lambda: Verifications.is_displayed(
            page.web_dashboards_browse_page.get_dashboard_by_name(expected)))

    @staticmethod
    @allure.step("Open a dashboard from the starred dashboards page")
    def open_starred_dashboard():
        UiActions.click(page.web_side_menu_nav.get_starred_nav())
        WebFlows.open_a_dashboard_board()

    @staticmethod
    @allure.step("Change dashboard position in page and save")
    def change_dashboard_position():
        browse_page = page.web_dashboards_browse_page
        UiActions.click(browse_page.get_edit_button())
        x_before = browse_page.get_panel_title_bar().rect['x']
        UiActions.drag_element_by_coordinates(browse_page.get_panel_title_bar(), 400, 0)
        UiActions.click(browse_page.get_save_dashboard())
        UiActions.click(browse_page.get_modal_save_dashboard())
        # After the save Grafana offers to edit again
        wait_until_gone(page_objects.web_objects.dashboards_browse_page.modal_save_dashboard)
        conf.driver.refresh()
        x_after = browse_page.get_panel_title_bar().rect['x']
        assert x_after > x_before, f'The panel did not move, position before: {x_before}, after: {x_after}'

    @staticmethod
    @allure.step("Search and check the checkbox of a dashboard")
    def search_and_check_dashboard():
        name = get_data("dashboard_name")
        UiActions.update_text(page.web_dashboards_browse_page.get_search_bar(), name)
        retry_when_stale(lambda: UiActions.click(page.web_dashboards_browse_page.get_dashboard_checkbox(name)))

    @staticmethod
    @allure.step("Delete a dashboard")
    def delete_dashboard():
        UiActions.click(page.web_dashboards_browse_page.get_delete_button())
        UiActions.update_text(page.web_dashboards_browse_page.get_confirm_delete_input(), 'Delete')
        UiActions.click(page.web_dashboards_browse_page.get_approve_delete_button())
        wait_for_number_of_elements(page.web_dashboards_browse_page.get_dashboards_names, 0)
        Verifications.verify_number_of_elements(page.web_dashboards_browse_page.get_dashboards_names(), 0)



# Parameters for "TC04: Filter the users list" from test_web.py, imported from Users_CSV File
users_testdata = [(user, count) for user, count in read_csv(get_path('Users_CSV'))]
