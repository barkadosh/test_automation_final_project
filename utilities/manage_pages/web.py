import test_cases.conftest as conf
from PageObject.Web.dashboards_browse_page import BrowseDashboards
from PageObject.Web.dashboards_new_dashboard_page import NewDashboard
from PageObject.Web.dashboards_popups_menus import DashboardPopup
from PageObject.Web.login_page import LoginPage
from PageObject.Web.main_page import MainPage
from PageObject.Web.server_admin_new_user_page import ServerAdminNewUser
from PageObject.Web.server_admin_page import ServerAdminPage
from PageObject.Web.server_admin_popup_menu import ServerAdminPopUp
from PageObject.Web.side_menu_nav import SideMenuNav
from PageObject.Web.upper_menu import UpperMenuPage

# Web page objects, created by init_web_pages when the driver is ready
web_login = None
web_main = None
web_upper_menu = None
web_side_menu_nav = None
web_server_admin_popup_menu = None
web_server_admin = None
web_server_admin_new_user = None
web_dashboards_popups_menus = None
web_dashboards_new_dashboard_page = None
web_dashboards_browse_page = None


###########################################
# Function Name: init_web_pages
# Function Description: Initiate the web page objects
###########################################
def init_web_pages():
    global web_login
    global web_main
    global web_upper_menu
    global web_side_menu_nav
    global web_server_admin_popup_menu
    global web_server_admin
    global web_server_admin_new_user
    global web_dashboards_popups_menus
    global web_dashboards_new_dashboard_page
    global web_dashboards_browse_page
    web_login = LoginPage(conf.driver)
    web_main = MainPage(conf.driver)
    web_upper_menu = UpperMenuPage(conf.driver)
    web_side_menu_nav = SideMenuNav(conf.driver)
    web_server_admin_popup_menu = ServerAdminPopUp(conf.driver)
    web_server_admin = ServerAdminPage(conf.driver)
    web_server_admin_new_user = ServerAdminNewUser(conf.driver)
    web_dashboards_popups_menus = DashboardPopup(conf.driver)
    web_dashboards_new_dashboard_page = NewDashboard(conf.driver)
    web_dashboards_browse_page = BrowseDashboards(conf.driver)
