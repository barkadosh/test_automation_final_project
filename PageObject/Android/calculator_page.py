import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.mobile as page
from PageObject.base_page import MobileActions, Verifications
from test_cases import conftest as conf
from utilities.common_ops import get_data, wait
from utilities.enums import For


class CalculatorConstants:
    CURRENCY = '£'
    YEARS = ' yrs'
    PERCENT = '%'
    STARTUP_MESSAGES_WAIT = 3  # seconds. Most devices show no message, don't wait the full time for it


class CalculatorElements:
    APPROVE_NOTIF = (By.XPATH, "//*[@resource-id='com.android.permissioncontroller:id/continue_button']")
    ALRT_MSG_OK = (By.XPATH, "//*[@resource-id='android:id/button1']")
    AMOUNT = (By.ID, "etAmount")
    TERM = (By.ID, "etTerm")
    RATE = (By.ID, "etRate")
    CALCULATE = (By.ID, "btnCalculate")
    SAVE = (By.ID, "btnSave")
    REPAYMENT = (By.ID, "tvRepayment")
    INTEREST = (By.ID, "tvInterestOnly")

    def __init__(self, driver):
        self.driver = driver

    def get_approve_notif(self):
        return self.driver.find_element(*self.APPROVE_NOTIF)

    def get_alrt_msg_ok(self):
        return self.driver.find_element(*self.ALRT_MSG_OK)

    # Android shows these messages over the app when it was built for an older version
    def get_startup_messages(self):
        return (self.driver.find_elements(*self.APPROVE_NOTIF)
                or self.driver.find_elements(*self.ALRT_MSG_OK))

    def get_amount(self):
        return self.driver.find_element(*self.AMOUNT)

    def get_term(self):
        return self.driver.find_element(*self.TERM)

    def get_rate(self):
        return self.driver.find_element(*self.RATE)

    def get_calculate(self):
        return self.driver.find_element(*self.CALCULATE)

    def get_save(self):
        return self.driver.find_element(*self.SAVE)

    def get_repayment(self):
        return self.driver.find_element(*self.REPAYMENT)

    def get_interest(self):
        return self.driver.find_element(*self.INTEREST)


class CalculatorFlows:
    @staticmethod
    @allure.step('Close the messages Android shows when the app starts')
    def close_startup_messages():
        conf.driver.implicitly_wait(CalculatorConstants.STARTUP_MESSAGES_WAIT)
        try:
            for _ in range(2):  # Permissions screen and "built for an older version" alert
                buttons = page.mobile_calculator.get_startup_messages()
                if not buttons:
                    break
                MobileActions.click(buttons[0])
        finally:
            conf.driver.implicitly_wait(int(get_data('WaitTime')))

    @staticmethod
    @allure.step('Fill in mortgage details flow')
    def mortgage_flow(amount, term, rate, save):
        MobileActions.update_text(page.mobile_calculator.get_amount(), amount)
        MobileActions.update_text(page.mobile_calculator.get_term(), term)
        MobileActions.update_text(page.mobile_calculator.get_rate(), rate)
        MobileActions.click(page.mobile_calculator.get_calculate())
        wait(For.ELEMENT_DISPLAYED, page.mobile_calculator.REPAYMENT)
        if save:
            MobileActions.click(page.mobile_calculator.get_save())

    @staticmethod
    @allure.step('Fill in mortgage details flow')
    def verify_mortgage_repayment(expected):
        actual = page.mobile_calculator.get_repayment().text
        Verifications.verify_equals(actual, CalculatorConstants.CURRENCY + expected)

    # Fix structure like current and trans time flows!!!!!!!!
    @staticmethod
    @allure.step('Set the transaction variables in calculator page')
    def set_transaction_details(amount, term, rate):
        global amount_calculator
        global term_calculator
        global rate_calculator
        global repayment_calculator
        global interest_calculator
        amount_calculator = CalculatorConstants.CURRENCY + str(float(amount))
        term_calculator = str(float(term)) + CalculatorConstants.YEARS
        rate_calculator = str(float(rate)) + CalculatorConstants.PERCENT
        repayment_calculator = page.mobile_calculator.get_repayment().text
        interest_calculator = page.mobile_calculator.get_interest().text

    @staticmethod
    @allure.step('Return transactions details in calculator page')
    def get_transaction_details():
        return amount_calculator, term_calculator, rate_calculator, repayment_calculator, interest_calculator
