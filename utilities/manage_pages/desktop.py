import test_cases.conftest as conf
# The modules are imported, and not the classes, because the pages import this module too
import PageObject.Desktop.standard_page as standard_page

# Desktop page objects, created by init_desktop_pages when the driver is ready
standard_calc = None


###########################################
# Function Name: init_desktop_pages
# Function Description: Initiate the desktop page objects
###########################################
def init_desktop_pages():
    global standard_calc
    standard_calc = standard_page.StandardElements(conf.driver)
