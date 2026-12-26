import time

import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait

import utilities.manage_pages.electron as page
from PageObject.base_page import UiActions, Verifications
from test_cases import conftest as conf
from utilities.common_ops import get_data


class TaskConstants:
    FILTER_WAIT = 3  # seconds
    DELETE_WAIT = 0.5  # seconds
    EMPTY_LIST_WAIT = 5  # seconds, the time the app has to remove the last task
    DRAG_OFFSET = (1331, 88.59)  # pixels


class TaskElements:
    CREATE_FIELD = (By.CSS_SELECTOR, "input.input_b5pqF")
    TASKS = (By.CSS_SELECTOR, "div.view_2Ow90")
    COMPLETE_CHECKBOX = (By.XPATH, "//*[@class='toggleIconsWrapper_2kpi8']")
    TASK_DONE = (By.XPATH, "//*[@class='label_5i8SP completed_bHv-Q']")
    TASK_NOT_DONE = (By.XPATH, "//*[@class='label_5i8SP']")
    DELETE_BUTTONS = (By.XPATH, "//*[@class='destroy_19w1q']")
    TOGGLE_ALL_COMPLETED = (By.XPATH, "//*[@class='allCompletedIconWrapper_2rCqr']")
    VISIBILITY_PANEL = (By.XPATH, "//*[@class='toggleVisibilityPanel_hNPyc']")
    CLOSE_VISIBILITY_PANEL = (By.CSS_SELECTOR, "div.toggleVisibilityPanel_hNPyc.isVisible_1VByM")
    COMPLETED_FILTER = (By.XPATH, "//button[contains(text(),'Completed')]")
    ALL_FILTER = (By.XPATH, "//*/div[@class='statusWrapper_fkjww']/button[contains(text(),'All')]")
    COLOR_DROPDOWN = (By.XPATH, "//div[@class='topWrapper_2caNE']/*[name()='svg']")
    COLOR_GREEN = (By.CSS_SELECTOR,
                   "div.wrapper_3Kpfj.vertical_di1oV.tagList_2NRe0>span[style='background: rgb(114, 204, 87);']")
    DRAG_TASK = (By.XPATH, "//div[@class='taskWrapper_2u8dN']/*[name()='svg']")

    def __init__(self, driver):
        self.driver = driver

    def get_create_field(self):
        return self.driver.find_element(*self.CREATE_FIELD)

    def get_tasks(self):
        return self.driver.find_elements(*self.TASKS)

    def get_complete_checkbox(self):
        return self.driver.find_elements(*self.COMPLETE_CHECKBOX)

    def get_task_done(self):
        return self.driver.find_elements(*self.TASK_DONE)

    def get_task_not_done(self):
        return self.driver.find_elements(*self.TASK_NOT_DONE)

    def get_toggle_all_completed(self):
        return self.driver.find_element(*self.TOGGLE_ALL_COMPLETED)

    def get_visibility_panel(self):
        return self.driver.find_element(*self.VISIBILITY_PANEL)

    def get_close_visibility_panel(self):
        return self.driver.find_element(*self.CLOSE_VISIBILITY_PANEL)

    def get_completed_filter(self):
        return self.driver.find_element(*self.COMPLETED_FILTER)

    def get_all_filter(self):
        return self.driver.find_element(*self.ALL_FILTER)

    def get_delete_buttons(self):
        return self.driver.find_elements(*self.DELETE_BUTTONS)

    def get_color_dropdown(self):
        return self.driver.find_element(*self.COLOR_DROPDOWN)

    def get_color_green(self):
        return self.driver.find_element(*self.COLOR_GREEN)

    def get_drag_task(self):
        return self.driver.find_elements(*self.DRAG_TASK)


class TaskFlows:
    @staticmethod
    @allure.step("Add new task flow")
    def add_new_task_flow(task_name):
        UiActions.update_text(page.electron_task.get_create_field(), task_name)
        UiActions.update_text(page.electron_task.get_create_field(), Keys.RETURN)

    @staticmethod
    @allure.step("Get the number of tasks flow")
    def get_number_of_task_flow():
        return len(page.electron_task.get_tasks())

    @staticmethod
    @allure.step("Click on the first task complete checkbox")
    def click_task_checkbox(i):
        UiActions.click(page.electron_task.get_complete_checkbox()[i])

    @staticmethod
    @allure.step("Click on the first task complete checkbox")
    def click_toggle_all_completed_checkbox():
        UiActions.click(page.electron_task.get_toggle_all_completed())

    @staticmethod
    @allure.step("Click on completed tasks filter")
    def filter_tasks_completed():
        UiActions.click(page.electron_task.get_visibility_panel())
        time.sleep(TaskConstants.FILTER_WAIT)  # Can't use a wait method, exception 'EventFiringWebElement' object is not subscriptable
        UiActions.click(page.electron_task.get_completed_filter())

    @staticmethod
    @allure.step("Click on completed tasks filter")
    def filter_all_tasks():
        UiActions.click(page.electron_task.get_all_filter())
        UiActions.click(page.electron_task.get_close_visibility_panel())

    @staticmethod
    @allure.step("Delete all tasks from the list")
    def delete_all_tasks_flow():
        for x in range(TaskFlows.get_number_of_task_flow()):
            time.sleep(TaskConstants.DELETE_WAIT)
            UiActions.mouse_hover_tooltip(page.electron_task.get_delete_buttons()[0])

    @staticmethod
    @allure.step("Verify there are no tasks in the list")
    def verify_no_tasks():
        conf.driver.implicitly_wait(0)  # Looking for tasks in an empty list would wait the full time
        try:
            WebDriverWait(conf.driver, TaskConstants.EMPTY_LIST_WAIT).until(lambda _: not page.electron_task.get_tasks())
        except TimeoutException:
            pass  # The verification fails with the number of tasks that were left
        finally:
            tasks = page.electron_task.get_tasks()
            conf.driver.implicitly_wait(int(get_data('WaitTime')))
        Verifications.verify_number_of_elements(tasks, 0)

    @staticmethod
    @allure.step("Add task with color")
    def add_colored_task_flow(task_name):
        UiActions.update_text(page.electron_task.get_create_field(), task_name)
        UiActions.click(page.electron_task.get_color_dropdown())
        UiActions.click(page.electron_task.get_color_green())
        UiActions.update_text(page.electron_task.get_create_field(), Keys.RETURN)

    @staticmethod
    @allure.step("Drag a new task to the bottom of the list")
    def change_task_position():
        UiActions.drag_element_by_coordinates(page.electron_task.get_drag_task()[0], *TaskConstants.DRAG_OFFSET)
