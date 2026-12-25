import csv
import os
import time
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

import allure
from dotenv import load_dotenv
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

import test_cases.conftest as conf

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_ROOT / 'configuration' / 'data.xml'

load_dotenv(PROJECT_ROOT / '.env')


###########################################
# Function Name: get_data
# Function Description: This function reads a configuration value. An environment variable named AUT_<NODE NAME>
# (upper case) wins over the external xml file
# Function Parameters: String - the node name
# Function Return: String - the node value
###########################################
def get_data(node_name):
    override = os.getenv('AUT_' + node_name.upper())
    if override:
        return override
    node = ET.parse(CONFIG_FILE).getroot().find('.//' + node_name)
    if node is None:
        raise KeyError(f'"{node_name}" is not defined in {CONFIG_FILE}')
    return node.text or ''


###########################################
# Function Name: get_path
# Function Description: This function reads a path from the configuration, relative paths start at the project root
# Function Parameters: String - the node name
# Function Return: Path - absolute path
###########################################
def get_path(node_name):
    return PROJECT_ROOT / get_data(node_name)


###########################################
# Function Name: read_csv
# Function Description: This function reads data from external csv file
# Function Parameters: String - file_name
# Function Return: String - data
###########################################
def read_csv(file_name):
    data = []
    with open(file_name, newline='') as file:
        reader = csv.reader(file)
        for row in reader:
            data.insert(len(data), row)
        return data


###########################################
# Function Name: wait
# Function Description: Explicitly Wait for a web element - this function get the wait time from the config file,
# and wait for the appearance of the web element
# Function Parameters: String(Enum) - for_element , Web element - elem
# Documentation:
# https://www.selenium.dev/selenium/docs/api/py/webdriver_support/selenium.webdriver.support.expected_conditions.html?highlight=expected
###########################################
def wait(for_element, elem):
    if for_element == 'element_exist':
        WebDriverWait(conf.driver, int(get_data('WaitTime'))).until(EC.presence_of_element_located((elem[0], elem[1])))

    elif for_element == 'element_displayed':
        WebDriverWait(conf.driver, int(get_data('WaitTime'))).until(
            EC.visibility_of_element_located((elem[0], elem[1])))

    elif for_element == 'element_to_be_clickable':
        WebDriverWait(conf.driver, int(get_data('WaitTime'))).until(
            EC.element_to_be_clickable((elem[0], elem[1])))

###########################################
# Function Name: wait_for_element_text
# Function Description: Explicitly Wait for a web element text - this function get the wait time from the config file,
# and wait for the text of the web element
# Function Parameters: String(Enum) - for_element , Web element - elem, text - String
###########################################
def wait_for_element_text(for_element, elem, text):
    if for_element == 'text_present_in_element':
        WebDriverWait(conf.driver, int(get_data('WaitTime'))).until(
            EC.text_to_be_present_in_element((elem[0], elem[1]), text))


###########################################
# Function Name: wait_for_number_of_elements
# Function Description: Wait until a list has the expected number of elements. It doesn't fail when the time is over,
# the verification that comes after it reports the actual number
# Function Parameters: Function - get_elements, a page object function that returns the list, int - number
###########################################
def wait_for_number_of_elements(get_elements, number):
    conf.driver.implicitly_wait(0)  # otherwise an empty list takes the full implicit wait
    try:
        WebDriverWait(conf.driver, int(get_data('WaitTime'))).until(lambda _: len(get_elements()) == number)
    except TimeoutException:
        pass
    finally:
        conf.driver.implicitly_wait(int(get_data('WaitTime')))


###########################################
# Function Name: retry_when_stale
# Function Description: Run an action again when the page replaced the element in the middle of it (a list that reloads)
# Function Parameters: Function - action, finds the element and uses it
# Function Return: the result of the action
###########################################
def retry_when_stale(action):
    def attempt(_):
        return [action()]  # a list is always true, also when the action returns nothing

    return WebDriverWait(conf.driver, int(get_data('WaitTime')),
                         ignored_exceptions=[StaleElementReferenceException]).until(attempt)[0]


###########################################
# Function Name: wait_until_gone
# Function Description: Wait until a web element disappears
# Function Parameters: Web element - elem
###########################################
def wait_until_gone(elem):
    conf.driver.implicitly_wait(0)
    try:
        WebDriverWait(conf.driver, int(get_data('WaitTime'))).until(EC.invisibility_of_element_located(elem))
    finally:
        conf.driver.implicitly_wait(int(get_data('WaitTime')))


###########################################
# Function Name: get_time_stamp
# Function Description: This function get the time stamp for the file name of the allure screenshots
# Function Return: Flot - time stamp
###########################################
def get_time_stamp():
    return time.time()


###########################################
# Function Name: get_current_date
# Function Description: This function get the current date for test_verify_time in test_mobile
# Function Return: string - date
###########################################
def get_current_date():
    return datetime.now().strftime("%d-%m-%Y")


###########################################
# Function Name: get_current_hour
# Function Description: This function get the current hour (hour:minutes) for test_verify_time in test_mobile
# Function Return: string - hour
###########################################
def get_current_hour():
    return datetime.now().strftime("%H:%M")


###########################################
# Function Name: save_screenshot()
# Function Description: This function save screenshots to allure report at the end of some of the test cases
###########################################
def save_screenshot():
    folder = get_path('ScreenshotPath')
    folder.mkdir(parents=True, exist_ok=True)
    image = str(folder / f'screen_{get_time_stamp()}.png')
    conf.driver.get_screenshot_as_file(image)
    allure.attach.file(image, attachment_type=allure.attachment_type.PNG)
