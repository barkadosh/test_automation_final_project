from selenium.webdriver.common.by import By

bookmarks_nav = (By.CSS_SELECTOR, "a[data-testid='data-testid Nav menu item'][href='/bookmarks']")
starred_nav = (By.CSS_SELECTOR, "a[data-testid='data-testid Nav menu item'][href='/dashboards?starred']")
dashboards_nav = (By.CSS_SELECTOR, "a[data-testid='data-testid Nav menu item'][href='/dashboards']")
explore_nav = (By.CSS_SELECTOR, "a[data-testid='data-testid Nav menu item'][href='/explore']")
alerting_nav = (By.CSS_SELECTOR, "a[data-testid='data-testid Nav menu item'][href='/alerting']")
connections_nav = (By.CSS_SELECTOR, "a[data-testid='data-testid Nav menu item'][href='/connections']")
administration_nav = (By.CSS_SELECTOR, "a[data-testid='data-testid Nav menu item'][href='/admin']")


class SideMenuNav:
    def __init__(self, driver):
        self.driver = driver

    def get_bookmarks_nav(self):
        return self.driver.find_element(bookmarks_nav[0], bookmarks_nav[1])

    def get_starred_nav(self):
        return self.driver.find_element(starred_nav[0], starred_nav[1])

    def get_dashboards_nav(self):
        return self.driver.find_element(dashboards_nav[0], dashboards_nav[1])

    def get_explore_nav(self):
        return self.driver.find_element(explore_nav[0], explore_nav[1])

    def get_alerting_nav(self):
        return self.driver.find_element(alerting_nav[0], alerting_nav[1])

    def get_connections_nav(self):
        return self.driver.find_element(connections_nav[0], connections_nav[1])

    def get_administration_nav(self):
        return self.driver.find_element(administration_nav[0], administration_nav[1])
