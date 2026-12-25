import test_cases.conftest as conf
# The modules are imported, and not the classes, because the pages import this module too
import PageObject.Android.calculator_page as android_calculator
import PageObject.Android.saved_page as android_saved
import PageObject.iOS.calculator_page as ios_calculator
import PageObject.iOS.saved_page as ios_saved
from utilities.common_ops import get_data

# Mobile page objects, created by init_mobile_pages when the driver is ready
mobile_calculator = None
mobile_save = None


###########################################
# Function Name: init_mobile_pages
# Function Description: Initiate the mobile page objects
###########################################
def init_mobile_pages():
    global mobile_calculator
    global mobile_save
    if get_data('Mobile_Device').lower() == 'ios':
        calculator, saved = ios_calculator, ios_saved
    else:
        calculator, saved = android_calculator, android_saved
    mobile_calculator = calculator.CalculatorElements(conf.driver)
    mobile_save = saved.SavedElements(conf.driver)
