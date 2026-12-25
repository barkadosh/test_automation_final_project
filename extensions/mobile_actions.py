import allure
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput

from extensions.ui_actions import UiActions
from test_cases import conftest as conf


# W3C touch gestures. TouchAction and MultiAction were removed from Appium.
class MobileActions(UiActions):
    @staticmethod
    @allure.step('Tap on element')
    def tap(elem, times=1):
        x, y = MobileActions._center(elem)
        for _ in range(times):
            MobileActions._perform([((x, y), (x, y))], duration=50)

    @staticmethod
    @allure.step('Swipe screen')
    def swipe(start_x, start_y, end_x, end_y, duration):
        MobileActions._perform([((start_x, start_y), (end_x, end_y))], duration)

    @staticmethod
    @allure.step('Zoom on element')
    def zoom(elem, pixel=200):
        x, y = MobileActions._center(elem)
        MobileActions._perform([((x, y + 10), (x, y + pixel)), ((x, y - 10), (x, y - pixel))])

    @staticmethod
    @allure.step('Pinch on element')
    def pinch(elem, pixel=200):
        x, y = MobileActions._center(elem)
        MobileActions._perform([((x, y + pixel), (x, y + 10)), ((x, y - pixel), (x, y - 10))])

    @staticmethod
    def _center(elem):
        rect = elem.rect
        return rect['x'] + rect['width'] / 2, rect['y'] + rect['height'] / 2

    # Every finger is a pair of points: ((start_x, start_y), (end_x, end_y)). All the fingers move together.
    @staticmethod
    def _perform(fingers, duration=500):
        # The event listener wrapper is not a real driver, the actions need the driver inside it
        driver = getattr(conf.driver, 'wrapped_driver', conf.driver)
        actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, 'finger0'))
        for i, (start, end) in enumerate(fingers):
            if i == 0:
                finger = actions.pointer_inputs[0]
            else:
                finger = actions.add_pointer_input(interaction.POINTER_TOUCH, f'finger{i}')
            finger.create_pointer_move(duration=0, x=int(start[0]), y=int(start[1]), origin='viewport')
            finger.create_pointer_down(button=0)
            finger.create_pointer_move(duration=duration, x=int(end[0]), y=int(end[1]),
                                       origin='viewport')
            finger.create_pointer_up(button=0)
        actions.perform()
