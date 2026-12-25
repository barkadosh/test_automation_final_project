from selenium.webdriver.common.by import By

search = (By.CSS_SELECTOR, "input[placeholder^='Search user']")
new_user = (By.CSS_SELECTOR, "a[href='admin/users/create']")
users_list = (By.CSS_SELECTOR, "table>tbody a[title='Edit user']")
delete = (By.XPATH, "//button[contains(., 'Delete user')]")
confirm_delete = (By.CSS_SELECTOR, "[data-testid='data-testid Confirm Modal Danger Button']")
close_alert = (By.CSS_SELECTOR, "button[aria-label='Close alert']")


class ServerAdminPage:
    def __init__(self, driver):
        self.driver = driver

    def get_search(self):
        return self.driver.find_element(search[0], search[1])

    def get_new_user(self):
        return self.driver.find_element(new_user[0], new_user[1])

    def get_users_list(self):
        return self.driver.find_elements(users_list[0], users_list[1])

    def get_delete(self):
        return self.driver.find_element(delete[0], delete[1])

    def confirm_delete(self):
        return self.driver.find_element(confirm_delete[0], confirm_delete[1])

    def close_alert(self):
        return self.driver.find_element(close_alert[0], close_alert[1])

    def get_user_by_index(self, index):
        return self.get_users_list()[index]

    def get_user_by_username(self, user):
        return self.driver.find_element(By.XPATH, f"//table//a[@title='Edit user' and .='{user}']")
