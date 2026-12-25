import allure
import pytest

from PageObject.DemoApp.drag_page import DemoDragFlows
from PageObject.DemoApp.forms_page import DemoFormsConstants, DemoFormsFlows
from PageObject.DemoApp.login_page import DemoLoginConstants, DemoLoginFlows
from PageObject.DemoApp.main_page import DemoMainFlows
from PageObject.DemoApp.swipe_page import DemoSwipeFlows
from utilities.common_ops import get_data


# python -m pytest test_demo_app.py -s -v --alluredir=allure-output

# This test cases test the WebdriverIO demo app, the same tests run on Android and on iOS (Mobile_Device in data.xml)
@pytest.mark.usefixtures('init_demo_app_driver')
class TestDemoApp:
    # Without it, the report shows the Android and the iOS runs of a test as one test that ran twice
    @pytest.fixture(autouse=True)
    def add_platform_to_report(self):
        allure.dynamic.parameter('Platform', 'iOS' if get_data('Mobile_Device').lower() == 'ios' else 'Android')

    @allure.title('TC01: Login')
    @allure.description('This test logs in with a valid email and password')
    @pytest.mark.sanity
    def test_login(self):
        DemoMainFlows.open_login()
        DemoLoginFlows.login(DemoLoginConstants.EMAIL, DemoLoginConstants.PASSWORD)
        DemoMainFlows.verify_text(DemoLoginConstants.LOGIN_MESSAGE)
        DemoMainFlows.close_message()

    @allure.title('TC02: Login with wrong details')
    @allure.description('This test verifies the error messages of an invalid email and a short password')
    def test_login_errors(self):
        DemoMainFlows.open_login()
        DemoLoginFlows.login(DemoLoginConstants.INVALID_EMAIL, DemoLoginConstants.SHORT_PASSWORD)
        DemoMainFlows.verify_text(DemoLoginConstants.EMAIL_ERROR)
        DemoMainFlows.verify_text(DemoLoginConstants.PASSWORD_ERROR)

    @allure.title('TC03: Sign up')
    @allure.description('This test creates a new user')
    def test_sign_up(self):
        DemoMainFlows.open_login()
        DemoLoginFlows.sign_up(DemoLoginConstants.EMAIL, DemoLoginConstants.PASSWORD)
        DemoMainFlows.verify_text(DemoLoginConstants.SIGN_UP_MESSAGE)
        DemoMainFlows.close_message()

    @allure.title('TC04: Input field')
    @allure.description('This test types a text and verifies that the app shows it')
    def test_input_field(self):
        DemoMainFlows.open_forms()
        DemoFormsFlows.type_and_verify(DemoFormsConstants.TEXT)

    @allure.title('TC05: Switch')
    @allure.description('This test turns the switch on and off')
    def test_switch(self):
        DemoMainFlows.open_forms()
        DemoFormsFlows.verify_switch(DemoFormsConstants.SWITCH_IS_OFF)
        DemoFormsFlows.click_switch()
        DemoFormsFlows.verify_switch(DemoFormsConstants.SWITCH_IS_ON)
        DemoFormsFlows.click_switch()
        DemoFormsFlows.verify_switch(DemoFormsConstants.SWITCH_IS_OFF)

    @allure.title('TC06: Dropdown')
    @allure.description('This test chooses a value from the dropdown')
    def test_dropdown(self):
        DemoMainFlows.open_forms()
        DemoFormsFlows.choose_from_dropdown(DemoFormsConstants.DROPDOWN_VALUE)
        DemoFormsFlows.verify_dropdown(DemoFormsConstants.DROPDOWN_VALUE)

    @allure.title('TC07: Swipe the cards')
    @allure.description('This test swipes through all the cards')
    def test_swipe_cards(self):
        DemoMainFlows.open_swipe()
        DemoSwipeFlows.swipe_and_verify_cards()

    @allure.title('TC08: Drag and drop')
    @allure.description('This test solves the puzzle and starts it again')
    def test_drag_and_drop(self):
        DemoMainFlows.open_drag()
        DemoDragFlows.solve_puzzle()
        DemoDragFlows.verify_solved()
        DemoDragFlows.retry()
