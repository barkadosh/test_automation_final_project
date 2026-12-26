import test_cases.conftest as conf
# The modules are imported, and not the classes, because the pages import this module too
import PageObject.Mobile.MortgageCalc.calculator_page as calculator_page
import PageObject.Mobile.MortgageCalc.saved_page as saved_page

# Mortgage calculator page objects, created by init_mobile_pages when the driver is ready
mobile_calculator = None
mobile_save = None


###########################################
# Function Name: init_mobile_pages
# Function Description: Initiate the mortgage calculator page objects, the app has only an Android version
###########################################
def init_mobile_pages():
    global mobile_calculator
    global mobile_save
    mobile_calculator = calculator_page.CalculatorElements(conf.driver)
    mobile_save = saved_page.SavedElements(conf.driver)
