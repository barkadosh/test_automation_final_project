import test_cases.conftest as conf
from PageObject.Android import calculator_page as android_calculator, saved_page as android_saved
from PageObject.iOS import calculator_page as ios_calculator, saved_page as ios_saved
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
    mobile_calculator = calculator.CalculatorPage(conf.driver)
    mobile_save = saved.SavedPage(conf.driver)
