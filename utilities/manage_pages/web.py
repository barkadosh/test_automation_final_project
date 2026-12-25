import test_cases.conftest as conf
# The modules are imported, and not the classes, because the pages import this module too
import PageObject.Web.dashboards_browse_page as dashboards_browse_page
import PageObject.Web.dashboards_new_dashboard_page as dashboards_new_dashboard_page
import PageObject.Web.dashboards_popups_menus as dashboards_popups_menus
import PageObject.Web.login_page as login_page
import PageObject.Web.main_page as main_page
import PageObject.Web.server_admin_new_user_page as server_admin_new_user_page
import PageObject.Web.server_admin_page as server_admin_page
import PageObject.Web.server_admin_popup_menu as server_admin_popup_menu
import PageObject.Web.side_menu_nav as side_menu_nav
import PageObject.Web.upper_menu as upper_menu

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
    web_login = login_page.LoginElements(conf.driver)
    web_main = main_page.MainElements(conf.driver)
    web_upper_menu = upper_menu.UpperMenuElements(conf.driver)
    web_side_menu_nav = side_menu_nav.SideMenuElements(conf.driver)
    web_server_admin_popup_menu = server_admin_popup_menu.ServerAdminPopupElements(conf.driver)
    web_server_admin = server_admin_page.ServerAdminElements(conf.driver)
    web_server_admin_new_user = server_admin_new_user_page.ServerAdminNewUserElements(conf.driver)
    web_dashboards_popups_menus = dashboards_popups_menus.DashboardsPopupElements(conf.driver)
    web_dashboards_new_dashboard_page = dashboards_new_dashboard_page.NewDashboardElements(conf.driver)
    web_dashboards_browse_page = dashboards_browse_page.BrowseDashboardsElements(conf.driver)
