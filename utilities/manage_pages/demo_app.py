import test_cases.conftest as conf
# The modules are imported, and not the classes, because the pages import this module too
import PageObject.Mobile.DemoApp.drag_page as drag_page
import PageObject.Mobile.DemoApp.forms_page as forms_page
import PageObject.Mobile.DemoApp.login_page as login_page
import PageObject.Mobile.DemoApp.main_page as main_page
import PageObject.Mobile.DemoApp.swipe_page as swipe_page
from utilities.common_ops import get_data

# Demo app page objects, created by init_demo_app_pages when the driver is ready
demo_main = None
demo_login = None
demo_forms = None
demo_swipe = None
demo_drag = None


###########################################
# Function Name: init_demo_app_pages
# Function Description: Initiate the demo app page objects. Most of the elements are the same on Android and iOS,
# the screens with differences have a class for iOS
###########################################
def init_demo_app_pages():
    global demo_main
    global demo_login
    global demo_forms
    global demo_swipe
    global demo_drag
    ios = get_data('Mobile_Device').lower() == 'ios'
    demo_main = (main_page.DemoMainElementsIOS if ios else main_page.DemoMainElements)(conf.driver)
    demo_login = login_page.DemoLoginElements(conf.driver)
    demo_forms = (forms_page.DemoFormsElementsIOS if ios else forms_page.DemoFormsElements)(conf.driver)
    demo_swipe = (swipe_page.DemoSwipeElementsIOS if ios else swipe_page.DemoSwipeElements)(conf.driver)
    demo_drag = drag_page.DemoDragElements(conf.driver)
