import os

import pytest
from appium import webdriver as appium_webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from appium.options.windows import WindowsOptions
from applitools.selenium import Eyes
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from utilities.common_ops import get_data, get_path, save_screenshot
from utilities.event_listener import EventListener
from utilities.manage_pages.desktop import init_desktop_pages
from utilities.manage_pages.electron import init_electron_pages
from utilities.manage_pages.mobile import init_mobile_pages
from utilities.manage_pages.web import init_web_pages

driver = None
mobile_size = None
db_connector = None


###########################################
# Function Name: applitools_enabled
# Function Description: Visual tests run only when they are switched on and an API key is available
###########################################
def applitools_enabled():
    return get_data('ExecuteApplitools').lower() == 'yes' and bool(get_data('ApplitoolsAPI'))


###########################################
# Function Name: init_web_driver
# Function Description: This function initiate the web driver for the tests cases in test_web.py module
###########################################
@pytest.fixture(scope="class")
def init_web_driver(request):
    if applitools_enabled():
        globals()['driver'] = get_web_driver()
    else:
        edriver = get_web_driver()
        globals()['driver'] = EventFiringWebDriver(edriver, EventListener())
    driver = globals()['driver']
    if is_headless():
        driver.set_window_size(1920, 1080)  # there is no screen to maximize to
    else:
        driver.maximize_window()
    driver.implicitly_wait(int(get_data('WaitTime')))
    driver.get(get_data('Url'))
    request.cls.driver = driver
    init_web_pages()
    yield
    driver.quit()
    globals()['driver'] = None


###########################################
# Function Name: eyes
# Function Description: This fixture gives a test the Applitools client, and skips the test when it is disabled
###########################################
@pytest.fixture
def eyes():
    if not applitools_enabled():
        pytest.skip('Applitools is disabled or AUT_APPLITOOLSAPI is not set')
    client = Eyes()
    client.api_key = get_data('ApplitoolsAPI')
    yield client
    client.abort()


###########################################
# Function Name: init_mobile_driver
# Function Description: This function initiate the mobile driver for the tests cases in test_mobile.py module
###########################################
@pytest.fixture(scope="class")
def init_mobile_driver(request):
    edriver = get_mobile_driver()
    globals()['driver'] = EventFiringWebDriver(edriver, EventListener())
    driver = globals()['driver']
    driver.implicitly_wait(int(get_data('WaitTime')))
    request.cls.driver = driver
    globals()['mobile_size'] = driver.get_window_size()
    request.cls.mobile_size = globals()['mobile_size']
    init_mobile_pages()
    if get_data('Mobile_Device').lower() == 'android':
        # Imported here because the flows import this module
        from PageObject.Android.mobile_flows import MobileFlows
        MobileFlows.close_startup_messages()
    yield
    driver.quit()
    globals()['driver'] = None


###########################################
# Function Name: init_electron_driver
# Function Description: This function initiate the electron driver for the tests cases in test_electron.py module
###########################################
@pytest.fixture(scope="class")
def init_electron_driver(request):
    edriver = get_electron_driver()
    globals()['driver'] = EventFiringWebDriver(edriver, EventListener())
    driver = globals()['driver']
    driver.implicitly_wait(int(get_data('WaitTime')))
    request.cls.driver = driver
    init_electron_pages()
    yield
    driver.quit()
    globals()['driver'] = None


###########################################
# Function Name: init_desktop_driver
# Function Description: This function initiate the WinApp driver for the tests cases in test_desktop.py module
###########################################
@pytest.fixture(scope="class")
def init_desktop_driver(request):
    edriver = get_desktop_driver()
    globals()['driver'] = EventFiringWebDriver(edriver, EventListener())
    driver = globals()['driver']
    driver.implicitly_wait(int(get_data('WaitTime')))
    request.cls.driver = driver
    init_desktop_pages()
    yield
    driver.quit()
    globals()['driver'] = None


###########################################
# Function Name: init_db_connector
# Function Description: This function initiate the database connector for the tests cases in test_web_db.py module
###########################################
@pytest.fixture(scope="class")
def init_db_connector(request):
    import mysql.connector  # only the DB tests need it

    db_connector = mysql.connector.connect(
        host=get_data('DBHost'),
        database=get_data('DBName'),
        user=get_data('DBUser'),
        password=get_data('DBPassword')
    )
    globals()['db_connector'] = db_connector
    request.cls.db_connector = db_connector
    yield
    db_connector.close()


###########################################
# Function Name: get_web_driver
# Function Description: This function call the web driver based on the web browser type
# and return it to the init_web_driver function
###########################################
def get_web_driver():
    # "Browser" is the Jenkins build parameter, without it the value comes from the configuration
    browser = (os.getenv('Browser') or get_data('Browser')).lower()
    browsers = {'chrome': get_chrome, 'firefox': get_firefox, 'edge': get_edge}
    if browser not in browsers:
        raise ValueError(f'Unrecognized browser: {browser}')
    return browsers[browser]()


###########################################
# Function Name: get_mobile_driver
# Function Description: This function call the mobile driver based on the device type
# and return it to the init_mobile_driver function
###########################################
def get_mobile_driver():
    device = get_data('Mobile_Device').lower()
    if device == 'android':
        return get_android()
    if device == 'ios':
        return get_ios()
    raise ValueError(f'Unrecognized mobile OS: {device}')


###########################################
# Function Name: get_electron_driver
# Function Description: This function get the electron driver and return it to the init_electron_driver function
###########################################
def get_electron_driver():
    options = webdriver.ChromeOptions()
    options.binary_location = get_data('Electron_App')
    # Selenium 4 speaks only the W3C protocol, the old driver of this app needs to be told to use it
    options.add_experimental_option('w3c', True)
    return webdriver.Chrome(service=ChromeService(get_data('Electron_Driver')), options=options)


###########################################
# Function Name: get_desktop_driver
# Function Description: This function get the WinApp driver and return it to the init_desktop_driver function.
# WinAppDriver does not support the W3C protocol, so the session goes through Appium and its "windows" driver
###########################################
def get_desktop_driver():
    options = WindowsOptions()
    options.app = get_data('ApplicationName')
    return appium_webdriver.Remote(get_data('WinAppDriverService'), options=options)


###########################################
# Function Name: is_headless
# Function Description: This function tells if the browser should run without a window (CI)
###########################################
def is_headless():
    return get_data('Headless').lower() == 'yes'


###########################################
# Function Name: get_chrome
# Function Description: This function get the chrome webdriver and return it to the get_web_driver function.
# The driver itself is downloaded by Selenium Manager, which is part of Selenium
###########################################
def get_chrome():
    options = webdriver.ChromeOptions()
    options.add_experimental_option('prefs', {
        'download.default_directory': str(get_path('path_to_download_directory')),
        'download.prompt_for_download': False,
        'download.directory_upgrade': True,
        'plugins.always_open_pdf_externally': True,
        # The password dialogs of Chrome block the clicks on the page behind them
        'credentials_enable_service': False,
        'profile.password_manager_enabled': False,
        'profile.password_manager_leak_detection': False
    })
    if is_headless():
        options.add_argument('--headless=new')
    return webdriver.Chrome(options=options)


###########################################
# Function Name: get_firefox
# Function Description: This function get the firefox webdriver and return it to the get_web_driver function
###########################################
def get_firefox():
    options = webdriver.FirefoxOptions()
    if is_headless():
        options.add_argument('-headless')
    return webdriver.Firefox(options=options)


###########################################
# Function Name: get_edge
# Function Description: This function get the edge webdriver and return it to the get_web_driver function
###########################################
def get_edge():
    options = webdriver.EdgeOptions()
    if is_headless():
        options.add_argument('--headless=new')
    return webdriver.Edge(options=options)


###########################################
# Function Name: get_android
# Function Description: This function get the Android driver and return it to the get_mobile_driver function.
# With Android_Emulator set, Appium starts that emulator, otherwise it uses the phone with the given udid
###########################################
def get_android():
    options = UiAutomator2Options()
    emulator = get_data('Android_Emulator')
    if emulator:
        options.avd = emulator
        options.avd_launch_timeout = 180000
        options.avd_ready_timeout = 180000
    elif get_data('Udid_Android'):
        options.udid = get_data('Udid_Android')
    options.app = str(get_path('Android_App'))
    options.app_package = get_data('App_Package')
    options.app_activity = get_data('App_Activity')
    options.auto_grant_permissions = True
    return appium_webdriver.Remote(get_data('Appium_Server'), options=options)


###########################################
# Function Name: get_ios
# Function Description: This function get the IOS driver and return it to the get_mobile_driver function.
# With IOS_Simulator set, Appium starts that simulator, otherwise it uses the iPhone with the given udid.
# Both need an Appium server that runs on a Mac with Xcode
###########################################
def get_ios():
    options = XCUITestOptions()
    simulator = get_data('IOS_Simulator')
    if simulator:
        options.device_name = simulator
        if get_data('IOS_Version'):
            options.platform_version = get_data('IOS_Version')
    elif get_data('Udid_ios'):
        options.udid = get_data('Udid_ios')
    if get_data('IOS_App'):
        options.app = str(get_path('IOS_App'))
    options.bundle_id = get_data('Bundle_ID')
    return appium_webdriver.Remote(get_data('Appium_Server'), options=options)


###########################################
# Function Name: pytest_exception_interact
# Function Description: This function catch exceptions and errors and saves a screenshot for allure reports in
# allure-screen-shots folder
###########################################
def pytest_exception_interact(node, call, report):
    if report.failed and driver is not None:  # if it is None - > this is exception from API test
        try:
            save_screenshot()
        except WebDriverException as e:  # don't hide the original failure when the session is already dead
            print(f'Could not take a screenshot: {e}')
