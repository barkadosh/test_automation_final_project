from selenium.webdriver.common.by import By

search_bar = (By.CSS_SELECTOR, "[data-testid='data-testid Browse dashboards search input']")
dashboards_names = (By.CSS_SELECTOR, "main a[href^='/d/']")
delete_button = (By.CSS_SELECTOR, "[data-testid='data-testid browse dashboards delete button']")
confirm_delete_input = (By.CSS_SELECTOR, "[data-testid='data-testid Confirm Modal Input']")
approve_delete_button = (By.CSS_SELECTOR, "[data-testid='data-testid Confirm Modal Danger Button']")
# dashboard page
favorite_button = (By.CSS_SELECTOR, "button[aria-label^='Mark '][aria-label$='as favorite']")
edit_button = (By.CSS_SELECTOR, "[data-testid='data-testid Edit dashboard button']")
panel_title_bar = (By.CSS_SELECTOR, "[data-testid^='data-testid Panel header'] h2")
save_dashboard = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard button']")
modal_save_dashboard = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard drawer button']")


class BrowseDashboards:
    def __init__(self, driver):
        self.driver = driver

    def get_search_bar(self):
        return self.driver.find_element(search_bar[0], search_bar[1])

    def get_dashboards_names(self):
        return self.driver.find_elements(dashboards_names[0], dashboards_names[1])

    def get_delete_button(self):
        return self.driver.find_element(delete_button[0], delete_button[1])

    def get_confirm_delete_input(self):
        return self.driver.find_element(confirm_delete_input[0], confirm_delete_input[1])

    def get_approve_delete_button(self):
        return self.driver.find_element(approve_delete_button[0], approve_delete_button[1])

    def get_favorite_button(self):
        return self.driver.find_element(favorite_button[0], favorite_button[1])

    def get_edit_button(self):
        return self.driver.find_element(edit_button[0], edit_button[1])

    def get_panel_title_bar(self):
        return self.driver.find_element(panel_title_bar[0], panel_title_bar[1])

    def get_save_dashboard(self):
        return self.driver.find_element(save_dashboard[0], save_dashboard[1])

    def get_modal_save_dashboard(self):
        return self.driver.find_element(modal_save_dashboard[0], modal_save_dashboard[1])

    def get_dashboard_checkbox(self, name):
        return self.driver.find_element(By.CSS_SELECTOR, f"[data-testid='data-testid search row {name}'] label")

    def get_dashboard_by_name(self, name):
        return self.driver.find_element(By.XPATH, f"//main//a[starts-with(@href, '/d/') and .='{name}']")
