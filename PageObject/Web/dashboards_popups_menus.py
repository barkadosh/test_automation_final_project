from selenium.webdriver.common.by import By

new_button = (By.CSS_SELECTOR, "[data-testid='data-testid CreateNewButton New button']")
new_dashboard = (By.CSS_SELECTOR, "[data-testid='data-testid CreateNewButton New dashboard link']")


class DashboardPopup:
    def __init__(self, driver):
        self.driver = driver

    def get_new_button(self):
        return self.driver.find_element(new_button[0], new_button[1])

    def get_new_dashboard(self):
        return self.driver.find_element(new_dashboard[0], new_dashboard[1])
