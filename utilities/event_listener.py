from selenium.webdriver.support.events import AbstractEventListener

from utilities.hide_passwords import HIDDEN, hide_login


###################################################################################
# Events listeners - events descriptions for the console while running test cases #
###################################################################################
class EventListener(AbstractEventListener):
    button_text = None

    def before_navigate_to(self, url, driver):
        print("Before Navigating to", url)

    def after_navigate_to(self, url, driver):
        print("After Navigating to", url)

    def before_navigate_back(self, driver):
        print("Before Navigating Back", driver.current_url)

    def after_navigate_back(self, driver):
        print("After Navigating Back", driver.current_url)

    def before_navigate_forward(self, driver):
        print("Before Navigating Forward", driver.current_url)

    def after_navigate_forward(self, driver):
        print("After Navigating Forward", driver.current_url)

    def before_find(self, by, value, driver):
        print("Before Find Element:", value)

    def after_find(self, by, value, driver):
        print("After Find Element", value)

    def before_change_value_of(self, element, driver):
        if element.tag_name == "input":
            is_password = element.get_attribute("type") == "password"
            print("Before Change Value ", HIDDEN if is_password else hide_login(element.get_attribute("value")))
        else:
            print("Before Change Value ", element.text)

    def after_change_value_of(self, element, driver):
        if element.tag_name == "input":
            is_password = element.get_attribute("type") == "password"
            print("After Change Value ", HIDDEN if is_password else hide_login(element.get_attribute("value")))
        else:
            print("After Change Value ", element.text)

    def before_click(self, element, driver):
        # Only web inputs have a "value", mobile and desktop elements fail when asked for it
        if element.tag_name == "input":
            EventListener.button_text = element.get_attribute("value")
        else:
            EventListener.button_text = element.text
        print("Before Click ", EventListener.button_text)

    def after_click(self, element, driver):
        print("After Click ", EventListener.button_text)

    def before_execute_script(self, script, driver):
        print("Before Execute Script ", script)

    def after_execute_script(self, script, driver):
        print("After Execute Script ", script)

    def before_close(self, driver):
        print("Before Closing Tab")

    def after_close(self, driver):
        print("After Closing Tab")

    def before_quit(self, driver):
        print("Before Quiting Session")

    def after_quit(self, driver):
        print("After Quiting Session")

    def on_exception(self, exception, driver):
        print("On Exception: ", exception)
