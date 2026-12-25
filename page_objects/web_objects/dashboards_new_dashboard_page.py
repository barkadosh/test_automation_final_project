from selenium.webdriver.common.by import By

custom_grid = (By.XPATH, "//button[.='Custom grid']")
new_panel = (By.CSS_SELECTOR, "[data-testid='data-testid sidebar add new panel']")
configure_panel = (By.CSS_SELECTOR, "[data-testid='data-testid UnconfiguredPanel action-button configure']")
# Edit panel
all_visualizations = (By.CSS_SELECTOR, "[data-testid='data-testid Tab Visualizations']")
time_series = (By.CSS_SELECTOR, "[data-testid='data-testid Plugin visualization item Time series']")
panel_title = (By.ID, "panel-frame-options-title")
panel_description = (By.ID, "panel-frame-options-description")
panel_links = (By.CSS_SELECTOR, "[data-testid='data-testid Options group Panel links toggle']")
add_link = (By.XPATH, "//button[contains(., 'Add link')]")
link_title = (By.XPATH, "(//*[@role='dialog']//*[@role='textbox'])[1]")
link_url = (By.XPATH, "(//*[@role='dialog']//*[@role='textbox'])[2]")
save_link = (By.XPATH, "//*[@role='dialog']//button[.='Save']")
table_mode = (By.CSS_SELECTOR, "input[name='legend.displayMode'][title='Table']")
placement_right = (By.CSS_SELECTOR, "input[name='legend.placement'][title='Right']")
time_zone = (By.ID, "timezone")
browser_time = (By.XPATH, "//*[@data-testid='data-testid Select option' and contains(., 'Browser Time')]")
line_width_slider = (By.CSS_SELECTOR, "[role='slider'][aria-label='Line width']")
fill_opacity_slider = (By.CSS_SELECTOR, "[role='slider'][aria-label='Fill opacity']")
back_to_dashboard = (By.CSS_SELECTOR, "[data-testid='data-testid Back to dashboard button']")
# Save dashboard
save_dashboard = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard button']")
dashboard_name_field = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard title field']")
save_new_dashboard = (By.CSS_SELECTOR, "[data-testid='data-testid Save dashboard drawer button']")
# Saved dashboard
dashboard_name = (By.XPATH, "(//header//*[contains(@data-testid, 'breadcrumb')])[last()]")
dashboard_title = (By.CSS_SELECTOR, "[data-testid^='data-testid Panel header'] h2")


class NewDashboard:
    def __init__(self, driver):
        self.driver = driver

    def get_custom_grid(self):
        return self.driver.find_element(custom_grid[0], custom_grid[1])

    def get_new_panel(self):
        return self.driver.find_element(new_panel[0], new_panel[1])

    def get_configure_panel(self):
        return self.driver.find_element(configure_panel[0], configure_panel[1])

    def get_all_visualizations(self):
        return self.driver.find_element(all_visualizations[0], all_visualizations[1])

    def get_time_series(self):
        return self.driver.find_element(time_series[0], time_series[1])

    def get_panel_title(self):
        return self.driver.find_element(panel_title[0], panel_title[1])

    def get_panel_description(self):
        return self.driver.find_element(panel_description[0], panel_description[1])

    def get_panel_links(self):
        return self.driver.find_element(panel_links[0], panel_links[1])

    def get_add_link(self):
        return self.driver.find_element(add_link[0], add_link[1])

    def get_link_title(self):
        return self.driver.find_element(link_title[0], link_title[1])

    def get_link_url(self):
        return self.driver.find_element(link_url[0], link_url[1])

    def get_save_link(self):
        return self.driver.find_element(save_link[0], save_link[1])

    def get_table_mode(self):
        return self.driver.find_element(table_mode[0], table_mode[1])

    def get_placement_right(self):
        return self.driver.find_element(placement_right[0], placement_right[1])

    def get_time_zone(self):
        return self.driver.find_element(time_zone[0], time_zone[1])

    def get_browser_time(self):
        return self.driver.find_element(browser_time[0], browser_time[1])

    def get_line_width_slider(self):
        return self.driver.find_element(line_width_slider[0], line_width_slider[1])

    def get_fill_opacity_slider(self):
        return self.driver.find_element(fill_opacity_slider[0], fill_opacity_slider[1])

    def get_back_to_dashboard(self):
        return self.driver.find_element(back_to_dashboard[0], back_to_dashboard[1])

    def get_save_dashboard(self):
        return self.driver.find_element(save_dashboard[0], save_dashboard[1])

    def get_dashboard_name_field(self):
        return self.driver.find_element(dashboard_name_field[0], dashboard_name_field[1])

    def get_save_new_dashboard(self):
        return self.driver.find_element(save_new_dashboard[0], save_new_dashboard[1])

    def get_dashboard_title(self):
        return self.driver.find_element(dashboard_title[0], dashboard_title[1])

    def get_dashboard_name(self):
        return self.driver.find_element(dashboard_name[0], dashboard_name[1])
