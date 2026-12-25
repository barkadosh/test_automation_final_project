import allure
import pytest

from PageObject.base_page import Verifications
from PageObject.Desktop.standard_page import StandardFlows

# To run: start Appium (it starts WinAppDriver by itself): appium
# python -m pytest test_desktop.py -s -v --alluredir=allure-output

# This test cases test the functionality of a Windows Calculator app
@pytest.mark.usefixtures('init_desktop_driver')
class TestDesktopApp:
    @allure.title("TC01: Adding 2 numbers")
    @allure.description("This test adds 2 numbers and verify the result")
    def test_add_numbers_and_verify(self):
        StandardFlows.calculate_flow("1+7")
        Verifications.verify_equals(StandardFlows.get_result_flow(), '8')

    @allure.title("TC02: Arithmetic Actions")
    @allure.description("This test does arithmetic actions and verify")
    def test_arithmetic_actions(self):
        StandardFlows.calculate_flow('2*5+50/2-25')
        Verifications.verify_equals(StandardFlows.get_result_flow(), '5')

    @allure.title("TC03: Validate history list equations")
    @allure.description("Validate equations appears in history list and the last equation appears on top of the list")
    def test_history_validation(self):
        equation = '1+7'
        StandardFlows.calculate_flow(equation)
        StandardFlows.clear_flow()
        Verifications.verify_equals(StandardFlows.get_history_value().text,'1 + 7= 8')
        equation = '3+9'
        StandardFlows.calculate_flow(equation)
        StandardFlows.clear_flow()
        Verifications.verify_equals(StandardFlows.get_history_value().text, '3 + 9= 12')

    @allure.title("TC04: Retrieve result from history list")
    @allure.description("retrieve a result from history to calculator result section and make a calculation with it")
    def test_retriev_history(self):
        equation = '1+7'
        StandardFlows.calculate_flow(equation)
        StandardFlows.clear_flow()
        StandardFlows.retrieve_history()
        Verifications.verify_equals(StandardFlows.get_equation_flow(), '1 + 7=')
        Verifications.verify_equals(StandardFlows.get_result_flow(), '8')
        equation = '+5'
        StandardFlows.calculate_flow(equation)
        Verifications.verify_equals(StandardFlows.get_result_flow(), '13')

    @allure.title("TC05: Clear history list")
    @allure.description("Verify history list is empty after clicking on clear")
    def test_clear_history_validation(self):
        equation = '1+7'
        StandardFlows.calculate_flow(equation)
        StandardFlows.clear_flow()
        Verifications.is_exist(StandardFlows.clear_history())

    def teardown_method(self):
        StandardFlows.clear_flow()



# ~~~ My test cases ~~~
# Validate equation saved in history
# Display result from history
# Delete history