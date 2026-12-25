import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.desktop as page
from PageObject.base_page import UiActions


class StandardConstants:
    RESULT_PREFIX = 'Display is'
    EQUATION_PREFIX = 'Expression is'


class StandardElements:
    ZERO = (By.NAME, "Zero")
    ONE = (By.NAME, "One")
    TWO = (By.NAME, "Two")
    THREE = (By.NAME, "Three")
    FOUR = (By.NAME, "Four")
    FIVE = (By.NAME, "Five")
    SIX = (By.NAME, "Six")
    SEVEN = (By.NAME, "Seven")
    EIGHT = (By.NAME, "Eight")
    NINE = (By.NAME, "Nine")
    PLUS = (By.NAME, "Plus")
    MINUS = (By.NAME, "Minus")
    MULT = (By.NAME, "Multiply by")
    DIVIDE = (By.NAME, "Divide by")
    EQUALS = (By.NAME, "Equals")
    RESULT = (By.XPATH, "//*[@AutomationId='CalculatorResults']")
    CLEAR = (By.NAME, "Clear")
    HISTORY_VALUES = (By.XPATH, "//*[@AutomationId='HistoryListView']/*")
    CLEAR_HISTORY = (By.XPATH, "//*[@AutomationId='ClearHistory']")
    CLEARED_HISTORY_LIST = (By.XPATH, "//*[@AutomationId='HistoryEmpty']")
    EQUATION = (By.XPATH, "//*[@AutomationId='CalculatorExpression']")

    def __init__(self, driver):
        self.driver = driver

    def get_zero(self):
        return self.driver.find_element(*self.ZERO)

    def get_one(self):
        return self.driver.find_element(*self.ONE)

    def get_two(self):
        return self.driver.find_element(*self.TWO)

    def get_three(self):
        return self.driver.find_element(*self.THREE)

    def get_four(self):
        return self.driver.find_element(*self.FOUR)

    def get_five(self):
        return self.driver.find_element(*self.FIVE)

    def get_six(self):
        return self.driver.find_element(*self.SIX)

    def get_seven(self):
        return self.driver.find_element(*self.SEVEN)

    def get_eight(self):
        return self.driver.find_element(*self.EIGHT)

    def get_nine(self):
        return self.driver.find_element(*self.NINE)

    def get_plus(self):
        return self.driver.find_element(*self.PLUS)

    def get_minus(self):
        return self.driver.find_element(*self.MINUS)

    def get_mult(self):
        return self.driver.find_element(*self.MULT)

    def get_divide(self):
        return self.driver.find_element(*self.DIVIDE)

    def get_equals(self):
        return self.driver.find_element(*self.EQUALS)

    def get_result(self):
        return self.driver.find_element(*self.RESULT)

    def get_clear(self):
        return self.driver.find_element(*self.CLEAR)

    def get_history_values(self, i):
        return self.driver.find_elements(*self.HISTORY_VALUES)[i]

    def get_clear_history(self):
        return self.driver.find_element(*self.CLEAR_HISTORY)

    def get_cleared_history_list(self):
        return self.driver.find_element(*self.CLEARED_HISTORY_LIST)

    def get_equation(self):
        return self.driver.find_element(*self.EQUATION)


class StandardFlows:
    @staticmethod
    @allure.step('Calculate equation')
    def calculate_flow(equation):
        for i in equation:  # example equation: 1+9-5*100
            StandardFlows.calculator_click(i)
        UiActions.click(page.standard_calc.get_equals())

    @staticmethod
    def calculator_click(value):
        if value == '0':
            UiActions.click(page.standard_calc.get_zero())
        elif value == '1':
            UiActions.click(page.standard_calc.get_one())
        elif value == '2':
            UiActions.click(page.standard_calc.get_two())
        elif value == '3':
            UiActions.click(page.standard_calc.get_three())
        elif value == '4':
            UiActions.click(page.standard_calc.get_four())
        elif value == '5':
            UiActions.click(page.standard_calc.get_five())
        elif value == '6':
            UiActions.click(page.standard_calc.get_six())
        elif value == '7':
            UiActions.click(page.standard_calc.get_seven())
        elif value == '8':
            UiActions.click(page.standard_calc.get_eight())
        elif value == '9':
            UiActions.click(page.standard_calc.get_nine())
        elif value == '+':
            UiActions.click(page.standard_calc.get_plus())
        elif value == '-':
            UiActions.click(page.standard_calc.get_minus())
        elif value == '*':
            UiActions.click(page.standard_calc.get_mult())
        elif value == '/':
            UiActions.click(page.standard_calc.get_divide())
        else:
            raise Exception('Invalid Input')

    @staticmethod
    @allure.step("Get calculator result")
    def get_result_flow():
        result = page.standard_calc.get_result().text.replace(StandardConstants.RESULT_PREFIX, "").strip()
        return result

    @staticmethod
    @allure.step("Clear calculator result")
    def clear_flow():
        UiActions.click(page.standard_calc.get_clear())

    @staticmethod
    @allure.step("Click on history result")
    def retrieve_history():
        UiActions.click(page.standard_calc.get_history_values(0))

    @staticmethod
    @allure.step("Get history list web element")
    def get_history_value():
        history_value = page.standard_calc.get_history_values(0)
        return history_value

    @staticmethod
    @allure.step("clear and get history list web element")
    def clear_history():
        UiActions.click(page.standard_calc.get_clear_history())
        history_list = page.standard_calc.get_cleared_history_list()
        return history_list

    @staticmethod
    @allure.step("Get calculator equation")
    def get_equation_flow():
        equation = page.standard_calc.get_equation().text.replace(StandardConstants.EQUATION_PREFIX, "").strip()
        return equation
