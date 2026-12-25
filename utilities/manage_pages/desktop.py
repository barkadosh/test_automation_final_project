import test_cases.conftest as conf
from PageObject.Desktop.standard_page import StandardPage

# Desktop page objects, created by init_desktop_pages when the driver is ready
standard_calc = None


###########################################
# Function Name: init_desktop_pages
# Function Description: Initiate the desktop page objects
###########################################
def init_desktop_pages():
    global standard_calc
    standard_calc = StandardPage(conf.driver)
