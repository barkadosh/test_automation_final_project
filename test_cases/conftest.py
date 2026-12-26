import os

import allure
import allure_commons
import pytest
from appium import webdriver as appium_webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from appium.options.windows import WindowsOptions
from appium.webdriver.client_config import AppiumClientConfig
from applitools.selenium import Eyes
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from utilities.common_ops import (ALLURE_RESULTS, api_calls, get_app, get_data, get_path, open_allure_report,
                                  save_evidence)
from utilities.event_listener import EventListener
from utilities.hide_passwords import HidePasswords
from utilities.manage_pages.demo_app import init_demo_app_pages
from utilities.manage_pages.desktop import init_desktop_pages
from utilities.manage_pages.electron import init_electron_pages
from utilities.manage_pages.mobile import init_mobile_pages
from utilities.manage_pages.web import init_web_pages

# The values of Platform (AUT_PLATFORM), and the group of each one in the allure report
PLATFORMS = {'all': None, 'web': 'Web', 'api': 'API', 'db': 'Database', 'android': 'Android', 'ios': 'iOS',
             'electron': 'Electron', 'windows': 'Windows'}

driver = None
mobile_size = None
db_connector = None


###########################################
# Function Name: pytest_configure
# Function Description: Every run saves its allure results, also from the green arrow of PyCharm. Without --alluredir
# the results of the previous run are deleted, so the report shows only the last run. The passwords are hidden.
# When the chosen Platform is a mobile one, the mobile tests use its device
###########################################
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    if not config.option.allure_report_dir and not config.option.collectonly:
        config.option.allure_report_dir = str(ALLURE_RESULTS)
        config.option.clean_alluredir = True
    platform = get_data('Platform').lower()
    if platform not in PLATFORMS:
        raise pytest.UsageError(f'Unrecognized AUT_PLATFORM: {platform}. Choose one of: {", ".join(PLATFORMS)}')
    if platform in ('android', 'ios'):
        os.environ['AUT_MOBILE_DEVICE'] = platform
    allure_commons.plugin_manager.register(HidePasswords(), 'hide_passwords')


###########################################
# Function Name: pytest_unconfigure
# Function Description: This function opens the allure report at the end of the run (Open_Report in data.xml).
# Not in the pipeline (CI), it builds the report in a step of its own
###########################################
@pytest.hookimpl(trylast=True)
def pytest_unconfigure(config):
    if getattr(config, 'tests_ran', False) and get_data('Open_Report').lower() == 'yes' and not os.getenv('CI'):
        open_allure_report(config.option.allure_report_dir)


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
# Function Description: This function initiate the mobile driver for TestMortgageCalc in test_mobile.py module,
# the mortgage calculator has only an Android version
###########################################
@pytest.fixture(scope="class")
def init_mobile_driver(request):
    if get_mobile_platform() == 'iOS':
        pytest.skip('The mortgage calculator has only an Android version')
    edriver = get_mobile_driver()
    globals()['driver'] = EventFiringWebDriver(edriver, EventListener())
    driver = globals()['driver']
    driver.implicitly_wait(int(get_data('WaitTime')))
    request.cls.driver = driver
    globals()['mobile_size'] = driver.get_window_size()
    request.cls.mobile_size = globals()['mobile_size']
    init_mobile_pages()
    # Imported here because the page imports this module
    from PageObject.Mobile.MortgageCalc.calculator_page import CalculatorFlows
    CalculatorFlows.close_startup_messages()
    yield
    driver.quit()
    globals()['driver'] = None


###########################################
# Function Name: init_demo_app_driver
# Function Description: This function initiate the mobile driver for TestDemoApp in test_mobile.py module
###########################################
@pytest.fixture(scope="class")
def init_demo_app_driver(request):
    edriver = get_demo_app_driver()
    globals()['driver'] = EventFiringWebDriver(edriver, EventListener())
    driver = globals()['driver']
    driver.implicitly_wait(int(get_data('WaitTime')))
    request.cls.driver = driver
    init_demo_app_pages()
    # Imported here because the page imports this module
    from PageObject.Mobile.DemoApp.main_page import DemoMainFlows
    DemoMainFlows.wait_until_open()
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
    # The user that can log in to Grafana, its password is not saved in usersDB.sql
    cursor = db_connector.cursor()
    cursor.execute("UPDATE UsersFinalProjectAut SET name = %s, password = %s WHERE comment = 'correct'",
                   (get_data('Username'), get_data('Password')))
    db_connector.commit()
    cursor.close()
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
# Function Description: This function call the Android driver, with the mortgage calculator,
# and return it to the init_mobile_driver function
###########################################
def get_mobile_driver():
    return get_android()


###########################################
# Function Name: get_demo_app_driver
# Function Description: This function call the mobile driver based on the device type, with the demo app,
# and return it to the init_demo_app_driver function
###########################################
def get_demo_app_driver():
    device = get_data('Mobile_Device').lower()
    if device == 'android':
        return get_android('Demo_Android_App', 'Demo_App_Package', 'Demo_App_Activity')
    if device == 'ios':
        return get_ios('Demo_IOS_App', 'Demo_Bundle_ID')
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
# With Android_Emulator set, Appium starts that emulator, otherwise it uses the phone with the given udid.
# Function Parameters: the configuration nodes of the app
###########################################
def get_android(app='Android_App', package='App_Package', activity='App_Activity'):
    options = UiAutomator2Options()
    emulator = get_data('Android_Emulator')
    if emulator:
        options.avd = emulator
        options.avd_launch_timeout = 180000
        options.avd_ready_timeout = 180000
    elif get_data('Udid_Android'):
        options.udid = get_data('Udid_Android')
    options.app = get_app(app)
    options.app_package = get_data(package)
    options.app_activity = get_data(activity)
    options.auto_grant_permissions = True
    return appium_webdriver.Remote(get_data('Appium_Server'), options=options)


###########################################
# Function Name: get_ios
# Function Description: This function get the IOS driver and return it to the get_mobile_driver function.
# With IOS_Simulator set, Appium starts that simulator, otherwise it uses the iPhone with the given udid.
# Both need an Appium server that runs on a Mac with Xcode
# Function Parameters: the configuration nodes of the app
###########################################
def get_ios(app, bundle_id):
    options = XCUITestOptions()
    simulator = get_data('IOS_Simulator')
    if simulator:
        options.device_name = simulator
        if get_data('IOS_Version'):
            options.platform_version = get_data('IOS_Version')
    elif get_data('Udid_ios'):
        options.udid = get_data('Udid_ios')
    if get_data(app):
        options.app = get_app(app)
    options.bundle_id = get_data(bundle_id)
    # The first run starts the simulator and builds WebDriverAgent, it takes minutes
    options.simulator_startup_timeout = 300000
    options.wda_launch_timeout = 600000
    options.set_capability('appium:maxTypingFrequency', 30)  # Faster typing loses letters
    server = get_data('Appium_Server')
    return appium_webdriver.Remote(server, options=options,
                                   client_config=AppiumClientConfig(remote_server_addr=server, timeout=900))


###########################################
# Function Name: pytest_exception_interact
# Function Description: This function catch exceptions and errors and saves a screenshot for allure reports in
# allure-screen-shots folder, and the last API requests. A failed verification already has them in its step
###########################################
def pytest_exception_interact(node, call, report):
    if report.failed and not getattr(call.excinfo.value, 'evidence_saved', False):
        save_evidence('Failure screenshot')


###########################################
# Function Name: pytest_collection_modifyitems
# Function Description: This function groups the tests in the allure report by platform (parentSuite) and by the tested
# part (suite), see groupBy in allurerc.mjs. The demo app tests are under Android or iOS, by the device of the run.
# A new test class that is not in the list is displayed under test_cases.
# With Platform (AUT_PLATFORM) set, only the tests of that platform run
###########################################
def pytest_collection_modifyitems(config, items):
    mobile = get_mobile_platform()
    groups = {
        'TestApi': ('API', 'Grafana teams'),
        'TestWebDB': ('Database', 'Grafana login'),
        'TestWebUsers': ('Web', 'Grafana users'),
        'TestWebDashboard': ('Web', 'Grafana dashboards'),
        'TestDemoApp': (mobile, 'WebdriverIO demo app'),
        'TestMortgageCalc': ('Android', 'Mortgage calculator'),
        'TestDesktopApp': ('Windows', 'Calculator'),
        'TestElectron': ('Electron', 'ToDo list'),
    }
    for item in items:
        group = groups.get(item.cls.__name__ if item.cls else None)
        if group:
            item.add_marker(pytest.mark.allure_label(group[0], label_type='parentSuite'))
            item.add_marker(pytest.mark.allure_label(group[1], label_type='suite'))
    platform = PLATFORMS[get_data('Platform').lower()]
    if platform:
        chosen = [item for item in items if item.cls and groups.get(item.cls.__name__, ('',))[0] == platform]
        config.hook.pytest_deselected(items=[item for item in items if item not in chosen])
        items[:] = chosen


###########################################
# Function Name: get_mobile_platform
# Function Description: This function returns the platform of the mobile tests in this run, Android or iOS
###########################################
def get_mobile_platform():
    return 'iOS' if get_data('Mobile_Device').lower() == 'ios' else 'Android'


###########################################
# Function Name: pytest_runtest_setup
# Function Description: This function adds the platform to every mobile test in the report. Without it, the report shows
# the Android and the iOS runs of a test as one test that ran twice. It runs before the driver starts, so a test
# has a platform also when the device didn't start
###########################################
@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    if 'init_demo_app_driver' in item.fixturenames:
        allure.dynamic.parameter('Platform', get_mobile_platform())
    elif 'init_mobile_driver' in item.fixturenames:
        allure.dynamic.parameter('Platform', 'Android')


###########################################
# Function Name: pytest_runtest_call
# Function Description: This function runs before every test, the API requests of the setup don't belong to the test
###########################################
def pytest_runtest_call(item):
    api_calls.clear()
    item.config.tests_ran = True
