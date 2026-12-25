from selenium.webdriver.common.by import By

# The headline changes with the time of the day, the constant text is right below it
main_title = (By.XPATH, "//main//h1/following::*[normalize-space(text())][1]")


class MainPage:
    def __init__(self, driver):
        self.driver = driver

    def get_main_title(self):
        return self.driver.find_element(main_title[0], main_title[1])
