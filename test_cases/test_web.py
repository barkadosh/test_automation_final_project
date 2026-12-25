import allure

import pytest
from test_cases import conftest as conf
from utilities.enums import By
from PageObject.Web.dashboards_browse_page import BrowseDashboardsFlows
from PageObject.Web.dashboards_new_dashboard_page import NewDashboardFlows
from PageObject.Web.dashboards_popups_menus import DashboardsPopupFlows
from PageObject.Web.login_page import LoginConstants, LoginFlows
from PageObject.Web.main_page import MainConstants, MainFlows
from PageObject.Web.server_admin_new_user_page import ServerAdminNewUserConstants, ServerAdminNewUserFlows
from PageObject.Web.server_admin_page import ServerAdminConstants, ServerAdminFlows
from PageObject.Web.side_menu_nav import SideMenuFlows
from PageObject.Web.upper_menu import UpperMenuFlows


# Run command: python -m pytest test_web.py::TestWebUsers  -s -v -m run_this --alluredir=allure-output

# This test cases test the functionality of Grafana Dashboards and users management
@pytest.mark.usefixtures('init_web_driver')
class TestWebUsers:
    @allure.title("TC01: Login to Grafana")
    @allure.description("Verify a successful login to Grafana")
    @pytest.mark.sanity
    @pytest.mark.visual_test
    def test_verify_login(self):
        LoginFlows.login_flow(LoginConstants.USERNAME, LoginConstants.PASSWORD)
        MainFlows.verify_grafana_title(MainConstants.TITLE)

    @allure.title("TC02: Check upper menu buttons")
    @allure.description("This test check that the upper menu buttons are displayed")
    @pytest.mark.sanity
    def test_verify_upper_menu(self):
        UpperMenuFlows.verify_menu_buttons_flow_smart_assertions()  # smart-assertions

    #     UpperMenuFlows.verify_menu_buttons_flow()                   # my implementation

    @allure.title("TC03: Create and verify new users")
    @allure.description("This test create new users and check that the new users are displayed")
    def test_verify_new_users(self):
        ServerAdminFlows.open_users_page()
        ServerAdminNewUserFlows.create_user(*ServerAdminNewUserConstants.FIRST_USER)
        ServerAdminFlows.open_users_page()
        ServerAdminNewUserFlows.create_user(*ServerAdminNewUserConstants.SECOND_USER)
        ServerAdminFlows.open_users_page()
        ServerAdminFlows.verify_number_of_users(3)

    @allure.title("TC04: Filter the users list")
    @allure.description("This test filters the users list and check that the correct number of users are displayed")
    @pytest.mark.parametrize('search_value, expected_users', ServerAdminConstants.USERS_TEST_DATA)
    def test_search_filter(self, search_value, expected_users):
        ServerAdminFlows.open_users_page()
        ServerAdminFlows.search_user(search_value)
        ServerAdminFlows.verify_number_of_users(int(expected_users))

    @allure.title("TC05: Delete users")
    @allure.description("This test delete new users and check that the users are deleted")
    def test_verify_deleted_user(self):
        ServerAdminFlows.open_users_page()
        ServerAdminFlows.delete_user(By.USER, 'test1user')
        ServerAdminFlows.delete_user(By.INDEX, 1)
        ServerAdminFlows.verify_number_of_users(1)

    @allure.title("TC06: Visual testing - users chart")
    @allure.description("Check visually the users chart")
    @pytest.mark.visual_test
    def test_view_users_chart(self, eyes):
        ServerAdminFlows.open_users_page()
        eyes.open(conf.driver, "Grafana - users chart", "Check visually the users chart")
        eyes.check_window("Check users table")
        eyes.close()

    def teardown_method(self):
        MainFlows.grafana_home()


# Run command: python -m pytest test_web.py::TestWebDashboard -s -v -m run_this --alluredir=allure-output
@pytest.mark.usefixtures('init_web_driver')
class TestWebDashboard:
    @allure.title("TC01: Setup and create new dashboard ")
    @allure.description("Add settings, create and verify new dashboard in grafana")
    def test_create_new_dashboard(self):
        LoginFlows.login_flow(LoginConstants.USERNAME, LoginConstants.PASSWORD)
        DashboardsPopupFlows.open_create_dashboard_page()
        NewDashboardFlows.create_dashboard_changed_settings()
        NewDashboardFlows.verify_new_dashboard()

    @allure.title("TC02: Favorite a dashboard")
    @allure.description("Add dashboard to Favorite and validate the dashboard appear in the favorite menu")
    def test_favorite_a_dashboard(self):
        SideMenuFlows.open_brows_dashboards_page()
        BrowseDashboardsFlows.open_a_dashboard_board()
        BrowseDashboardsFlows.favorite_a_dashboard_and_verify()

    @allure.title("TC03: Change position of a dashboard")
    @allure.description("Drag a dashboard to another position and change is size")
    def test_change_position_and_size(self):
        BrowseDashboardsFlows.open_starred_dashboard()
        BrowseDashboardsFlows.change_dashboard_position()

    @allure.title("TC04: Delete a dashboard")
    @allure.description("Delete a dashboard from the browse dashboards page")
    @pytest.mark.run_this
    def test_delete_a_dashboard(self):
        SideMenuFlows.open_brows_dashboards_page()
        BrowseDashboardsFlows.search_and_check_dashboard()
        BrowseDashboardsFlows.delete_dashboard()

    def teardown_method(self):
        MainFlows.grafana_home()

