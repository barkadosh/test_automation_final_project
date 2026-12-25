"""
Base page: every action and verification that the pages share, one class for each kind.
"""
import time

import allure
import requests
from requests.auth import HTTPBasicAuth
from selenium.webdriver import ActionChains
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from smart_assertions import soft_assert, verify_expectations

import test_cases.conftest as conf
from utilities.common_ops import get_data, save_api_call, verification_evidence


class UiActions:
    # A click on an element that is still moving (animations, a menu that opens) can miss it without any error
    @staticmethod
    def wait_until_still(elem: WebElement, timeout=3):
        end = time.monotonic() + timeout
        previous = elem.rect
        while time.monotonic() < end:
            time.sleep(0.1)
            current = elem.rect
            if current == previous:
                return
            previous = current

    @staticmethod
    @allure.step("Click on element")
    def click(elem: WebElement):
        UiActions.wait_until_still(elem)
        elem.click()

    @staticmethod
    @allure.step("Click and hold")
    def click_and_hold(elem: WebElement):
        ActionChains(conf.driver).click_and_hold(elem).perform()

    @staticmethod
    @allure.step("Updating text")
    def update_text(elem: WebElement, value: str):
        elem.send_keys(value)

    # Type over the existing text. Unlike clear, the field is never empty, so it doesn't show a validation error
    @staticmethod
    @allure.step("Replacing text")
    def replace_text(elem: WebElement, value: str):
        elem.send_keys(Keys.CONTROL, 'a')
        elem.send_keys(value)

    # For electron app - need to define here the action chains because the app rendering all the time-
    @staticmethod
    @allure.step("Mouse hover tooltip")
    def mouse_hover_tooltip(elem: WebElement):
        ActionChains(conf.driver).move_to_element(elem).click().perform()

    @staticmethod
    @allure.step("Mouse hover on a element without clicking")
    def mouse_hover_element(elem: WebElement):
        ActionChains(conf.driver).move_to_element(elem).perform()

    @staticmethod
    @allure.step("Mouse hover to elements")
    def mouse_hover(elem1: WebElement, elem2: WebElement):
        ActionChains(conf.driver).move_to_element(elem1).move_to_element(elem2).click().perform()

    @staticmethod
    @allure.step("Right click")
    def right_click(elem: WebElement):
        ActionChains(conf.driver).context_click(elem).perform()

    @staticmethod
    @allure.step("Drag and drop")
    def drag_and_drop(elem1: WebElement, elem2: WebElement):
        ActionChains(conf.driver).drag_and_drop(elem1, elem2).perform()

    # Click anywhere on element and drag it to specified location by coordinates
    @staticmethod
    @allure.step("Drag an element with coordinates")
    def drag_element_by_coordinates(elem: WebElement, x, y):
        ActionChains(conf.driver).click_and_hold(elem).move_by_offset(x, y).release().perform()

    @staticmethod
    @allure.step("Move to element with coordinates, click and hold and drag")
    def move_to_element_by_coordinates(elem: WebElement, x, y):
        width = elem.rect['x']
        height = elem.rect['y']
        ActionChains(conf.driver).move_to_element_with_offset(elem, width, height). \
            click_and_hold().move_by_offset(x, y).release().perform()

    # This function gets x, y coordinates and scroll to that location
    @staticmethod
    @allure.step("Scroll to element location")
    def scroll_to_element(elem):
        conf.driver.execute_script("arguments[0].scrollIntoView();", elem)

    @staticmethod
    @allure.step("Clear text field in elements")
    def clear(elem: WebElement):
        elem.clear()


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
    @allure.step('Swipe the page')
    def swipe_screen(direction):
        width = conf.mobile_size['width']
        height = conf.mobile_size['height']

        start_x = None
        start_y = None
        end_x = None
        end_y = None

        if direction == 'left':
            start_x = width * 0.9
            end_x = width * 0.1
            start_y = end_y = height * 0.5
        if direction == 'right':
            start_x = width * 0.1
            end_x = width * 0.9
            start_y = end_y = height * 0.5
        if direction == 'up':
            start_y = height * 0.1
            end_y = height * 0.9
            start_x = end_x = width * 0.5
        if direction == 'down':
            start_y = height * 0.9
            end_y = height * 0.1
            start_x = end_x = width * 0.5
        MobileActions.swipe(start_x, start_y, end_x, end_y, int(get_data('Swipe_Duration')))

    @staticmethod
    @allure.step('Swipe left on element')
    def swipe_left_on(elem):
        rect = elem.rect
        y = rect['y'] + rect['height'] / 2
        MobileActions.swipe(rect['x'] + rect['width'] * 0.8, y, rect['x'] + rect['width'] * 0.2, y,
                            int(get_data('Swipe_Duration')))

    @staticmethod
    @allure.step('Drag element to another element')
    def drag_to(elem, target):
        MobileActions._perform([(MobileActions._center(elem), MobileActions._center(target))], duration=1000)

    # iOS has no button that hides the keyboard, a tap outside of the field does it.
    # get_outside_elem is the page object function that finds the element to tap on
    @staticmethod
    @allure.step('Hide the keyboard')
    def hide_keyboard(get_outside_elem):
        if not conf.driver.is_keyboard_shown():
            return
        if get_data('Mobile_Device').lower() == 'ios':
            MobileActions.tap(get_outside_elem())
        else:
            conf.driver.hide_keyboard()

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


class APIActions:
    HEADER = {'Content-Type': 'application/json'}
    TIMEOUT = 30  # seconds

    @staticmethod
    @allure.step('GET Request')
    def get(path, user, password, params=None):
        response = requests.get(path, params=params, timeout=APIActions.TIMEOUT, auth=HTTPBasicAuth(user, password))
        save_api_call(response)
        return response

    @staticmethod
    @allure.step('Extract a value from the response')
    def extract_value_from_response(response, nodes):
        value = response.json()
        for node in nodes:
            value = value[node]
        return value

    @staticmethod
    @allure.step('POST Request')
    def post(path, payload, user, password):
        response = requests.post(path, json=payload, headers=APIActions.HEADER, timeout=APIActions.TIMEOUT, auth=HTTPBasicAuth(user, password))
        save_api_call(response)
        return response.status_code

    @staticmethod
    @allure.step('PUT Request')
    def put(path, payload, user, password):
        response = requests.put(path, json=payload, headers=APIActions.HEADER, timeout=APIActions.TIMEOUT, auth=HTTPBasicAuth(user, password))
        save_api_call(response)
        return response.status_code

    @staticmethod
    @allure.step('DELETE Request')
    def delete(path, user, password):
        response = requests.delete(path, timeout=APIActions.TIMEOUT, auth=HTTPBasicAuth(user, password))
        save_api_call(response)
        return response.status_code


class DBActions:
    @staticmethod
    @allure.step('Query Builder - WHERE statement')
    # SELECT columns From table WHERE where_name = %s, the connector fills in the value safely
    def query_builder(columns, table, where_name):
        cols = ','.join(columns)
        query = f'SELECT {cols} FROM {table} WHERE {where_name} = %s;'

        return query

    @staticmethod
    @allure.step('Get query result')
    def get_query_result(columns, table, where_name, where_value):
        query = DBActions.query_builder(columns, table, where_name)
        db_cursor = conf.db_connector.cursor()
        db_cursor.execute(query, (where_value,))
        result = db_cursor.fetchall()
        return result


class Verifications:
    # Every verification adds to its step in the allure report a screenshot, or the request and response of an API test,
    # see verification_evidence
    @staticmethod
    @allure.step("Verify list of actual elements is equal to expected elements")
    def verify_equals(actual, expected):
        with verification_evidence():
            assert actual == expected, f'Verify Equals Failed, Actual: {str(actual)} is not equal to Expected: {str(expected)}'

    @staticmethod
    @allure.step("Verify list of elements is equal to list of expected elements")
    def verify_lists_are_equals(actual, expected):
        Verifications.verify_equals(list(actual), list(expected))

    @staticmethod
    @allure.step("Verify there's an element from a list of elements that equal to expected and return that element")
    def verify_equals_from_list(elems, expected):
        with verification_evidence():
            for elem in elems:
                if elem.text == expected:
                    return elem
            raise AssertionError(f'No element with the text: {expected}')

    @staticmethod
    @allure.step("Verify element is displayed")
    def is_displayed(elem: WebElement):
        with verification_evidence():
            assert elem.is_displayed(), f'Verify Is Displayed Failed, Element: {elem.text} is not displayed'

    @staticmethod
    @allure.step("Verify element is not displayed")
    def is_not_displayed(elem: WebElement):
        with verification_evidence():
            assert not elem.is_displayed(), f'Verify Is Not Displayed Failed, Element: {elem.text} is displayed'

    # Verify Menu Buttons Flow Soft Using smart-assertions
    @staticmethod
    @allure.step("Soft verification of elements using smart-assertions")
    def soft_assert(elems):
        with verification_evidence():
            for i in range(len(elems)):
                soft_assert(elems[i].is_displayed())
            verify_expectations()

    # Verify Menu Buttons Flow Using My Implementation
    @staticmethod
    @allure.step("Soft verification of elements using my implementation")
    def soft_displayed(elems):
        with verification_evidence():
            failed_elems = []
            for i in range(len(elems)):
                if not elems[i].is_displayed():
                    failed_elems.insert(len(failed_elems), elems[i].get_attribute('aria-label'))
            if len(failed_elems) > 0:
                for failed_elem in failed_elems:
                    print(f'Soft Displayed Failed, Elements which have failed: {str(failed_elem)}')
                raise AssertionError('Soft Displayed Failed')

    @staticmethod
    @allure.step("Verify number of elements in list")
    def verify_number_of_elements(elems, size):
        with verification_evidence():
            assert len(elems) == size, f'Number of elements in list: {str(len(elems))} does not match Expected: {str(size)}'

    @staticmethod
    @allure.step("Verify web element is exist")
    def is_exist(elem: WebElement):
        with verification_evidence():
            assert elem is not None, 'Verify web element is exist failed, the element does not exist'

    @staticmethod
    @allure.step("Verify a number is greater than another number")
    def verify_greater(actual, smaller, message):
        with verification_evidence():
            assert actual > smaller, f'{message}, before: {smaller}, after: {actual}'
