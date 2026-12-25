import allure
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

import utilities.manage_pages.demo_app as page
from PageObject.base_page import MobileActions, Verifications
from test_cases import conftest as conf
from utilities.common_ops import wait
from utilities.enums import For


class DemoMainConstants:
    START_WAIT = 60  # seconds, the first start on a new emulator is slow


# The parts that all the screens share: the bottom menu, texts and messages
class DemoMainElements:
    HOME = (AppiumBy.ACCESSIBILITY_ID, 'Home')
    LOGIN = (AppiumBy.ACCESSIBILITY_ID, 'Login')
    FORMS = (AppiumBy.ACCESSIBILITY_ID, 'Forms')
    SWIPE = (AppiumBy.ACCESSIBILITY_ID, 'Swipe')
    DRAG = (AppiumBy.ACCESSIBILITY_ID, 'Drag')
    MESSAGE_OK = (AppiumBy.XPATH, "//android.widget.Button[@text='OK']")

    def __init__(self, driver):
        self.driver = driver

    def get_login(self):
        return self.driver.find_element(*self.LOGIN)

    def get_forms(self):
        return self.driver.find_element(*self.FORMS)

    def get_swipe(self):
        return self.driver.find_element(*self.SWIPE)

    def get_drag(self):
        return self.driver.find_element(*self.DRAG)

    def get_message_ok(self):
        return self.driver.find_element(*self.MESSAGE_OK)

    def text_locator(self, text):
        return AppiumBy.XPATH, f'//*[@text="{text}"]'

    def get_text(self, text):
        return self.driver.find_element(*self.text_locator(text))


class DemoMainElementsIOS(DemoMainElements):
    MESSAGE_OK = (AppiumBy.ACCESSIBILITY_ID, 'OK')

    def text_locator(self, text):
        return AppiumBy.IOS_PREDICATE, f'type == "XCUIElementTypeStaticText" AND label == "{text}"'


class DemoMainFlows:
    @staticmethod
    @allure.step('Wait until the app is open')
    def wait_until_open():
        WebDriverWait(conf.driver, DemoMainConstants.START_WAIT).until(
            EC.visibility_of_element_located(page.demo_main.HOME))

    @staticmethod
    @allure.step('Open the Login screen')
    def open_login():
        MobileActions.click(page.demo_main.get_login())

    @staticmethod
    @allure.step('Open the Forms screen')
    def open_forms():
        MobileActions.click(page.demo_main.get_forms())

    @staticmethod
    @allure.step('Open the Swipe screen')
    def open_swipe():
        MobileActions.click(page.demo_main.get_swipe())

    @staticmethod
    @allure.step('Open the Drag screen')
    def open_drag():
        MobileActions.click(page.demo_main.get_drag())

    @staticmethod
    @allure.step('Verify a text is displayed')
    def verify_text(text):
        wait(For.ELEMENT_DISPLAYED, page.demo_main.text_locator(text))
        Verifications.is_displayed(page.demo_main.get_text(text))

    @staticmethod
    @allure.step('Close the message')
    def close_message():
        MobileActions.click(page.demo_main.get_message_ok())
