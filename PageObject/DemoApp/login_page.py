import allure
from appium.webdriver.common.appiumby import AppiumBy

import utilities.manage_pages.demo_app as page
from PageObject.base_page import MobileActions


class DemoLoginConstants:
    EMAIL = 'test@example.com'
    PASSWORD = 'Password1'
    INVALID_EMAIL = 'not an email'
    SHORT_PASSWORD = '1234'
    LOGIN_MESSAGE = 'You are logged in!'
    SIGN_UP_MESSAGE = 'You successfully signed up!'
    EMAIL_ERROR = 'Please enter a valid email address'
    PASSWORD_ERROR = 'Please enter at least 8 characters'


class DemoLoginElements:
    SCREEN = (AppiumBy.ACCESSIBILITY_ID, 'Login-screen')
    LOGIN_TAB = (AppiumBy.ACCESSIBILITY_ID, 'button-login-container')
    SIGN_UP_TAB = (AppiumBy.ACCESSIBILITY_ID, 'button-sign-up-container')
    EMAIL = (AppiumBy.ACCESSIBILITY_ID, 'input-email')
    PASSWORD = (AppiumBy.ACCESSIBILITY_ID, 'input-password')
    REPEAT_PASSWORD = (AppiumBy.ACCESSIBILITY_ID, 'input-repeat-password')
    LOGIN = (AppiumBy.ACCESSIBILITY_ID, 'button-LOGIN')
    SIGN_UP = (AppiumBy.ACCESSIBILITY_ID, 'button-SIGN UP')

    def __init__(self, driver):
        self.driver = driver

    def get_screen(self):
        return self.driver.find_element(*self.SCREEN)

    def get_login_tab(self):
        return self.driver.find_element(*self.LOGIN_TAB)

    def get_sign_up_tab(self):
        return self.driver.find_element(*self.SIGN_UP_TAB)

    def get_email(self):
        return self.driver.find_element(*self.EMAIL)

    def get_password(self):
        return self.driver.find_element(*self.PASSWORD)

    def get_repeat_password(self):
        return self.driver.find_element(*self.REPEAT_PASSWORD)

    def get_login(self):
        return self.driver.find_element(*self.LOGIN)

    def get_sign_up(self):
        return self.driver.find_element(*self.SIGN_UP)


class DemoLoginFlows:
    @staticmethod
    @allure.step('Log in to the demo app')
    def login(email, password):
        MobileActions.click(page.demo_login.get_login_tab())
        MobileActions.clear(page.demo_login.get_email())
        MobileActions.update_text(page.demo_login.get_email(), email)
        MobileActions.clear(page.demo_login.get_password())
        MobileActions.update_text(page.demo_login.get_password(), password)
        MobileActions.hide_keyboard(page.demo_login.get_screen)
        MobileActions.click(page.demo_login.get_login())

    @staticmethod
    @allure.step('Sign up to the demo app')
    def sign_up(email, password):
        MobileActions.click(page.demo_login.get_sign_up_tab())
        MobileActions.clear(page.demo_login.get_email())
        MobileActions.update_text(page.demo_login.get_email(), email)
        MobileActions.clear(page.demo_login.get_password())
        MobileActions.update_text(page.demo_login.get_password(), password)
        MobileActions.clear(page.demo_login.get_repeat_password())
        MobileActions.update_text(page.demo_login.get_repeat_password(), password)
        MobileActions.hide_keyboard(page.demo_login.get_screen)
        MobileActions.click(page.demo_login.get_sign_up())
