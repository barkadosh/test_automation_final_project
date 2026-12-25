from time import strftime

import allure
from selenium.webdriver.common.by import By

import utilities.manage_pages.mobile as page
from PageObject.base_page import MobileActions, Verifications
from test_cases import conftest as conf
from utilities.common_ops import get_current_date, get_data


class SavedConstants:
    CURRENCY = '£'
    PERCENT = '%'
    SAVED_ON = 'Saved on '
    EMPTY_LIST_WAIT = 2  # seconds. The list is usually empty, don't wait the full time for it


class SavedElements:
    AMOUNT = (By.ID, "tvAmount")
    TERM = (By.ID, "tvTerm")
    RATE = (By.ID, "tvRate")
    DELETE = (By.ID, "btnDel")
    CONFIRM_DELETE = (By.XPATH, "//*[@text='OK']")
    CANCEL_CONFIRM_DELETE = (By.XPATH, "//*[@text='Cancel']")
    REPAYMENT = (By.ID, "tvRepayment")
    INTEREST = (By.ID, "tvInterestOnly")
    TIMESTAMP = (By.ID, "tvTimestamp")
    STRFTIME = (By.ID, "tvRef")

    def __init__(self, driver):
        self.driver = driver

    def get_amount(self):
        return self.driver.find_element(*self.AMOUNT)

    def get_term(self):
        return self.driver.find_element(*self.TERM)

    def get_rate(self):
        return self.driver.find_element(*self.RATE)

    def get_delete(self):
        return self.driver.find_element(*self.DELETE)

    def get_delete_buttons(self):
        return self.driver.find_elements(*self.DELETE)

    def get_confirm_delete(self):
        return self.driver.find_element(*self.CONFIRM_DELETE)

    def get_cancel_confirm_delete(self):
        return self.driver.find_element(*self.CANCEL_CONFIRM_DELETE)

    def get_repayment(self):
        return self.driver.find_element(*self.REPAYMENT)

    def get_interest(self):
        return self.driver.find_element(*self.INTEREST)

    def get_repayment_list(self):
        return self.driver.find_elements(*self.REPAYMENT)

    def get_timestamp(self):
        return self.driver.find_element(*self.TIMESTAMP)

    def get_strftime(self):
        return self.driver.find_element(*self.STRFTIME)


class SavedFlows:
    @staticmethod
    @allure.step('Verify rate in saved transactions')
    def verify_rate(expected):
        actual = page.mobile_save.get_rate().text
        Verifications.verify_equals(actual, expected + SavedConstants.PERCENT)

    @staticmethod
    @allure.step('Delete saved transaction')
    def delete_saved_trans():
        MobileActions.tap(page.mobile_save.get_delete())
        MobileActions.tap(page.mobile_save.get_confirm_delete())

    @staticmethod
    @allure.step('Delete all the saved transactions')
    def delete_all_saved_trans():
        conf.driver.implicitly_wait(SavedConstants.EMPTY_LIST_WAIT)
        try:
            while page.mobile_save.get_delete_buttons():
                SavedFlows.delete_saved_trans()
        finally:
            conf.driver.implicitly_wait(int(get_data('WaitTime')))

    @staticmethod
    @allure.step('Verify saved transaction is deleted')
    def verify_trans_is_deleted(repayment_amount):
        repayments = page.mobile_save.get_repayment_list()
        not_deleted = [repayment for repayment in repayments
                       if repayment.text == SavedConstants.CURRENCY + repayment_amount]
        Verifications.verify_number_of_elements(not_deleted, 0)

    @staticmethod
    @allure.step('Set the transaction variables in the saved transactions page')
    def set_saved_transaction_details():
        global amount_saved
        global term_saved
        global rate_saved
        global repayment_saved
        global interest_saved
        amount_saved = page.mobile_save.get_amount().text
        term_saved = page.mobile_save.get_term().text
        rate_saved = page.mobile_save.get_rate().text
        repayment_saved = page.mobile_save.get_repayment().text
        interest_saved = page.mobile_save.get_interest().text

    @staticmethod
    @allure.step('Return transactions details in the saved transactions page')
    def get_saved_transaction_details():
        return amount_saved, term_saved, rate_saved, repayment_saved, interest_saved

    @staticmethod
    @allure.step('Check current time')
    def check_current_time():
        current_date = get_current_date()
        print(current_date)
        current_time = strftime("%a %b %d %H:%M")
        current_year = strftime("%Y")
        current_strftime = current_time + ' ' + current_year
        print(current_strftime)
        return current_date, current_strftime

    @staticmethod
    @allure.step('Check transaction time')
    def check_trans_time():
        trans_date = page.mobile_save.get_timestamp().text
        current_hour = int(strftime("%H"))
        # Fix for a 1-day diversion between 00:00-02:00
        if 0 <= current_hour <= 2:
            trans_day = int(trans_date[10:11]) + 1
            trans_date = trans_date[0:10] + str(trans_day) + trans_date[11:19]
        print(trans_date)
        trans_strftime = page.mobile_save.get_strftime().text
        trans_strftime = trans_strftime[0:16] + trans_strftime[-5:]
        print(trans_strftime)
        return trans_date, trans_strftime
