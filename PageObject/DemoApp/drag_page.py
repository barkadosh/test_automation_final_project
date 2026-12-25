import allure
from appium.webdriver.common.appiumby import AppiumBy

import utilities.manage_pages.demo_app as page
from PageObject.base_page import MobileActions, Verifications
from utilities.common_ops import wait
from utilities.enums import For


class DemoDragConstants:
    # Left, center and right in the rows 1-3 of the puzzle
    PIECES = ('l1', 'c1', 'r1', 'l2', 'c2', 'r2', 'l3', 'c3', 'r3')


class DemoDragElements:
    RETRY = (AppiumBy.ACCESSIBILITY_ID, 'button-Retry')  # Appears when the puzzle is solved
    RENEW = (AppiumBy.ACCESSIBILITY_ID, 'renew')

    def __init__(self, driver):
        self.driver = driver

    def get_piece(self, name):
        return self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, f'drag-{name}')

    def get_target(self, name):
        return self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, f'drop-{name}')

    def get_retry(self):
        return self.driver.find_element(*self.RETRY)

    def get_renew(self):
        return self.driver.find_element(*self.RENEW)


class DemoDragFlows:
    @staticmethod
    @allure.step('Drag all the pieces to their places')
    def solve_puzzle():
        for name in DemoDragConstants.PIECES:
            MobileActions.drag_to(page.demo_drag.get_piece(name), page.demo_drag.get_target(name))

    @staticmethod
    @allure.step('Verify the puzzle is solved')
    def verify_solved():
        wait(For.ELEMENT_DISPLAYED, page.demo_drag.RETRY)
        Verifications.is_displayed(page.demo_drag.get_retry())

    @staticmethod
    @allure.step('Start the puzzle again')
    def retry():
        MobileActions.click(page.demo_drag.get_retry())
        wait(For.ELEMENT_DISPLAYED, page.demo_drag.RENEW)
        Verifications.is_displayed(page.demo_drag.get_renew())
