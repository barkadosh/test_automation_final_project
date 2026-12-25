import allure
import pytest
from utilities.enums import Save, Direction
from PageObject.Android.calculator_page import CalculatorFlows
from PageObject.Android.saved_page import SavedConstants, SavedFlows
from PageObject.base_page import MobileActions, Verifications
import utilities.manage_pages.mobile as page


# python -m pytest test_mobile.py -s -v --alluredir=allure-output


# This test cases test the functionality of
@pytest.mark.usefixtures('init_mobile_driver')
class TestMobile:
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
