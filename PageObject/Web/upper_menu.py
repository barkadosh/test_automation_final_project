from selenium.webdriver.common.by import By

home = (By.CSS_SELECTOR, "a[title='Home']")
search = (By.XPATH, "//header//button[contains(., 'Search')]")
quick_add = (By.CSS_SELECTOR, "[data-testid='data-testid Quick add button']")
help = (By.CSS_SELECTOR, "button[aria-label='Help']")
profile = (By.CSS_SELECTOR, "button[aria-label='Profile']")


class UpperMenuPage:
    def __init__(self, driver):
        self.driver = driver

    def get_home(self):
        return self.driver.find_element(home[0], home[1])

    def get_search(self):
        return self.driver.find_element(search[0], search[1])

    def get_quick_add(self):
        return self.driver.find_element(quick_add[0], quick_add[1])

    def get_help(self):
        return self.driver.find_element(help[0], help[1])

    def get_profile(self):
        return self.driver.find_element(profile[0], profile[1])
