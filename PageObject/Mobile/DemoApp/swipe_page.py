import allure
from appium.webdriver.common.appiumby import AppiumBy

import utilities.manage_pages.demo_app as page
from PageObject.base_page import MobileActions
from PageObject.Mobile.DemoApp.main_page import DemoMainFlows


class DemoSwipeConstants:
    # The titles of the cards, in their order
    CARDS = ('FULLY OPEN SOURCE', 'GREAT COMMUNITY', 'JS.FOUNDATION', 'SUPPORT VIDEOS', 'EXTENDABLE', 'COMPATIBLE')


class DemoSwipeElements:
    CAROUSEL = (AppiumBy.XPATH, "//*[@resource-id='Carousel']")

    def __init__(self, driver):
        self.driver = driver

    def get_carousel(self):
        return self.driver.find_element(*self.CAROUSEL)


class DemoSwipeElementsIOS(DemoSwipeElements):
    CAROUSEL = (AppiumBy.ACCESSIBILITY_ID, 'Carousel')


class DemoSwipeFlows:
    @staticmethod
    @allure.step('Swipe through all the cards and verify every one of them')
    def swipe_and_verify_cards():
        first, *others = DemoSwipeConstants.CARDS
        DemoMainFlows.verify_text(first)
        for title in others:
            MobileActions.swipe_left_on(page.demo_swipe.get_carousel())
            DemoMainFlows.verify_text(title)
