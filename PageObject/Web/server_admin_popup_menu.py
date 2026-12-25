from selenium.webdriver.common.by import By

# Cards in the Administration page
access_nav = (By.CSS_SELECTOR, "main a[href='/admin/access']")
users_nav = (By.CSS_SELECTOR, "main a[href='/admin/users']")


class ServerAdminPopUp:
    def __init__(self, driver):
        self.driver = driver

    def get_access_nav(self):
        return self.driver.find_element(access_nav[0], access_nav[1])

    def get_users_nav(self):
        return self.driver.find_element(users_nav[0], users_nav[1])
