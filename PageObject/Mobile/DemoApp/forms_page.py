import allure
from appium.webdriver.common.appiumby import AppiumBy

import utilities.manage_pages.demo_app as page
from PageObject.base_page import MobileActions, Verifications


class DemoFormsConstants:
    TEXT = 'Hello from the tests'
    SWITCH_IS_OFF = 'Click to turn the switch ON'
    SWITCH_IS_ON = 'Click to turn the switch OFF'
    DROPDOWN_VALUE = 'Appium is awesome'


class DemoFormsElements:
    INPUT = (AppiumBy.ACCESSIBILITY_ID, 'text-input')
    INPUT_RESULT = (AppiumBy.ACCESSIBILITY_ID, 'input-text-result')
    SWITCH = (AppiumBy.ACCESSIBILITY_ID, 'switch')
    SWITCH_TEXT = (AppiumBy.ACCESSIBILITY_ID, 'switch-text')
    DROPDOWN = (AppiumBy.ACCESSIBILITY_ID, 'Dropdown')
    DROPDOWN_VALUE = (AppiumBy.XPATH, "//*[@content-desc='Dropdown']//android.widget.EditText")

    def __init__(self, driver):
        self.driver = driver

    def get_input(self):
        return self.driver.find_element(*self.INPUT)

    def get_input_result(self):
        return self.driver.find_element(*self.INPUT_RESULT)

    def get_switch(self):
        return self.driver.find_element(*self.SWITCH)

    def get_switch_text(self):
        return self.driver.find_element(*self.SWITCH_TEXT)

    def get_dropdown(self):
        return self.driver.find_element(*self.DROPDOWN)

    def get_dropdown_value(self):
        return self.driver.find_element(*self.DROPDOWN_VALUE)

    # Android opens a list, a click on the value selects it
    def choose_value(self, value):
        MobileActions.click(self.driver.find_element(AppiumBy.XPATH, f"//android.widget.ListView/*[@text='{value}']"))


class DemoFormsElementsIOS(DemoFormsElements):
    DROPDOWN = (AppiumBy.ACCESSIBILITY_ID, 'dropdown-chevron')  # A click on the whole dropdown doesn't open it on iOS
    DROPDOWN_VALUE = (AppiumBy.IOS_CLASS_CHAIN, '**/*[`name == "Dropdown"`]/**/*[`name == "text_input"`]')
    WHEEL = (AppiumBy.CLASS_NAME, 'XCUIElementTypePickerWheel')
    WHEEL_DONE = (AppiumBy.ACCESSIBILITY_ID, 'done_button')

    # iOS opens a wheel, the text turns it to the value
    def choose_value(self, value):
        MobileActions.update_text(self.driver.find_element(*self.WHEEL), value)
        MobileActions.click(self.driver.find_element(*self.WHEEL_DONE))


class DemoFormsFlows:
    @staticmethod
    @allure.step('Type in the input field and verify the result')
    def type_and_verify(text):
        MobileActions.update_text(page.demo_forms.get_input(), text)
        MobileActions.hide_keyboard(page.demo_forms.get_input_result)
        Verifications.verify_equals(page.demo_forms.get_input_result().text, text)

    @staticmethod
    @allure.step('Click on the switch')
    def click_switch():
        MobileActions.click(page.demo_forms.get_switch())

    @staticmethod
    @allure.step('Verify the text next to the switch')
    def verify_switch(expected):
        Verifications.verify_equals(page.demo_forms.get_switch_text().text, expected)

    @staticmethod
    @allure.step('Choose a value from the dropdown')
    def choose_from_dropdown(value):
        MobileActions.click(page.demo_forms.get_dropdown())
        page.demo_forms.choose_value(value)

    @staticmethod
    @allure.step('Verify the dropdown value')
    def verify_dropdown(expected):
        Verifications.verify_equals(page.demo_forms.get_dropdown_value().text, expected)
