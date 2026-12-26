import allure
import pytest
from utilities.enums import Save, Direction
from PageObject.Mobile.DemoApp.drag_page import DemoDragFlows
from PageObject.Mobile.DemoApp.forms_page import DemoFormsConstants, DemoFormsFlows
from PageObject.Mobile.DemoApp.login_page import DemoLoginConstants, DemoLoginFlows
from PageObject.Mobile.DemoApp.main_page import DemoMainFlows
from PageObject.Mobile.DemoApp.swipe_page import DemoSwipeFlows
from PageObject.Mobile.MortgageCalc.calculator_page import CalculatorFlows
from PageObject.Mobile.MortgageCalc.saved_page import SavedConstants, SavedFlows
from PageObject.base_page import MobileActions, Verifications
import utilities.manage_pages.mobile as page


# To run on android with Windows PowerShell:
# $env:AUT_PLATFORM='android'; .venv\Scripts\python.exe -m pytest test_cases\test_mobile.py -s -v
# Only one app: add its class to the file name, test_mobile.py::TestMortgageCalc or test_mobile.py::TestDemoApp


# This test cases test the mortgage calculator, the app has only an Android version
@pytest.mark.usefixtures('init_mobile_driver')
class TestMortgageCalc:
    @allure.title("TC01: Verify mortgage repayment")
    @allure.description("This test verify that calculated transaction that are not saved"
                        " won't appear in the saved transaction")
    @pytest.mark.sanity
    @pytest.mark.xfail
    def test_verify_mortgage_repayment(self):  # This test will fail
        CalculatorFlows.mortgage_flow('1000', '5', '2.5', Save.NO)
        CalculatorFlows.verify_mortgage_repayment('17.94')

    @allure.title("TC02: Verify saved rate")
    @allure.description("This test verify saved transaction")
    @pytest.mark.sanity
    def test_verify_saved_details(self):
        CalculatorFlows.mortgage_flow('5000', '8', '3', Save.YES)
        CalculatorFlows.mortgage_flow('1000', '5', '2.5', Save.YES)
        MobileActions.swipe_screen(Direction.LEFT)
        SavedFlows.verify_rate('3.0')
        SavedFlows.delete_saved_trans()

    @allure.title("TC03: Verify transaction is deleted")
    @allure.description("this test verify transaction deleted transaction doesn't appears in the app")
    @pytest.mark.sanity
    def test_delete_saved_trans(self):
        MobileActions.swipe_screen(Direction.RIGHT)
        CalculatorFlows.mortgage_flow('1000', '5', '2.5', Save.YES)
        MobileActions.swipe_screen(Direction.LEFT)
        SavedFlows.delete_saved_trans()
        SavedFlows.verify_trans_is_deleted('17.94')

    @allure.title("TC04: Verify mortgage details")
    @allure.description("this test Verify amount, yrs, percentage, repayment, interest are the same in the calculator "
                        "and in the saved transaction")
    def test_mortgage_details(self):
        MobileActions.swipe_screen(Direction.RIGHT)
        CalculatorFlows.mortgage_flow('1000', '10', '10', Save.YES)
        CalculatorFlows.set_transaction_details('1000', '10', '10')
        actual = [CalculatorFlows.get_transaction_details()[0],
                  CalculatorFlows.get_transaction_details()[1],
                  CalculatorFlows.get_transaction_details()[2],
                  CalculatorFlows.get_transaction_details()[3],
                  CalculatorFlows.get_transaction_details()[4]]
        MobileActions.swipe_screen(Direction.LEFT)
        SavedFlows.set_saved_transaction_details()
        expected = [SavedFlows.get_saved_transaction_details()[0], SavedFlows.get_saved_transaction_details()[1],
                    SavedFlows.get_saved_transaction_details()[2], SavedFlows.get_saved_transaction_details()[3],
                    SavedFlows.get_saved_transaction_details()[4]]
        Verifications.verify_lists_are_equals(actual, expected)

    @allure.title("TC05: Verify transaction date and hour")
    @allure.description("this test Verify that transaction saved on the current date and hour (not including seconds)")
    def test_verify_time(self):
        MobileActions.swipe_screen(Direction.RIGHT)
        before_save = SavedFlows.check_current_time()
        CalculatorFlows.mortgage_flow('1000', '10', '10', Save.YES)
        after_save = SavedFlows.check_current_time()
        MobileActions.swipe_screen(Direction.LEFT)
        trans_date, trans_time = SavedFlows.check_trans_time()
        # The minute can change while the transaction is saved, both times are correct
        current_date, current_time = after_save if trans_time == after_save[1] else before_save
        # Verify saved on message shows the correct date
        Verifications.verify_equals(SavedConstants.SAVED_ON + current_date, trans_date)
        # Verify the header full date is correct
        Verifications.verify_equals(trans_time, current_time)

    @allure.title("TC06: Verify mortgage calculation")
    @allure.description("this test Verify the mortgage calculation is correct: amount*(1+precetage)/yrs")
    @pytest.mark.run_this
    def test_mortgage_calculation(self):
        MobileActions.swipe_screen(Direction.RIGHT)
        CalculatorFlows.mortgage_flow('1000', '1', '10', Save.NO)
        Verifications.verify_equals(page.mobile_calculator.get_repayment().text, '£91.67')

    def teardown_method(self):
        SavedFlows.delete_all_saved_trans()


# ~~~ My test cases ~~~
# TC04: Verify mortgage details- Verify amount, yrs, percentage, repayment, interest are the same in the calculator and in the saved transaction
# TC05: Verify transaction date and hour- Verify that the date and hour of the transaction is saved on the current time
# TC06: Verify mortgage calculation- Verify the mortgage calculation is correct = amount*(1+precetage)/yrs


# This test cases test the WebdriverIO demo app, the same tests run on Android and on iOS (Mobile_Device in data.xml)
@pytest.mark.usefixtures('init_demo_app_driver')
class TestDemoApp:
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
