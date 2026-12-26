# Full Stack Test Automation Project
[![Tests](https://github.com/barkadosh/test_automation_final_project/actions/workflows/tests.yml/badge.svg)](https://github.com/barkadosh/test_automation_final_project/actions/workflows/tests.yml)

This is a final test automation project for a Full Stack Test Automation Course in Python. 
This project covers:
* Functional and Visual test cases on a Web App.
* Functional test cases on Mobile Apps, on Android and iOS.
* Functional tests on Electron and Desktop Apps.
* API testing on a web service.
* Data testing on MySQL Data Base.

**[See the latest test report](https://barkadosh.github.io/test_automation_final_project/)** of the web, API, database, Android, iOS and Electron tests.

# Tools
* Pycharm IDE
* Python 3.15
* Selenium 4 webdriver.
* Python testing tool - Pytest.
* Appium 4 (UiAutomator2, XCUITest and Windows drivers).
* WinAppDriver.
* Windows SDK.
* MySql Data Base.
* Docker
* Allure 3

# Concepts Included: 
* Project Layers: 
  * Page object design.
  * Actions.
  * Verifications including smart assertions.
  * Workflows.
  * Enums.
  * Configuration file.
  * Test cases.
* Support of different browsers.
* Support of iOS and Android. 
* Visual Testing with Applitools.
* Reporting System - Allure 3 Reports. 
* Error handling including Events Listeners and screenshots (Allure).  
* External Files support (XML, CSV).
* pytest.ini (manage cross-project fixtures).
* Rest API Testing with Requests Python package.
* Data Base support
* CI/CD support with Jenkins and GitHub Actions.

# Applications that were tested on this project: 
* [Grafana](https://grafana.com/) - Web based.
* [ukMortgageCalc](https://github.com/barkadosh/test_automation_final_project/blob/master/Apps/APKs/ukMortgageCalc.apk) - Mobile apk.
* [WebdriverIO demo app](https://github.com/webdriverio/native-demo-app) - Mobile app for Android and iOS.
* [ToDo List](https://github.com/barkadosh/test_automation_final_project/blob/master/Apps/TodoList-Setup.exe) - Electron app.
* Windows Calculator - Desktop app.

# Project structure
```
PageObject/          One module for every page
  base_page.py       All the shared actions, one class for each kind: UiActions, MobileActions, APIActions,
                     DBActions and Verifications
  Web/  Electron/  Desktop/  API/  DB/
  Mobile/            A folder for every app
    MortgageCalc/    Android only
    DemoApp/         The same pages for Android and iOS, an ...ElementsIOS class holds the different locators
utilities/
  manage_pages/      Creates the page objects: web, mobile, demo_app, electron, desktop
test_cases/          The tests and their fixtures (conftest.py), and the manual tests of the demo app
configuration/       data.xml and the SQL of the test database
ddt/                 Test data
```

Every page module has the same three classes, for example `PageObject/Web/login_page.py`:

| Class | Holds |
|---|---|
| `LoginConstants` | Fixed values: texts, names, sizes, waits |
| `LoginElements` | The locators, and the functions that find the web elements. For an API these are the endpoints, for a database the table and columns |
| `LoginFlows` | The steps that the tests call |

# Getting started
You need Python 3.15, Docker, and Node.js 22.18 or newer (Appium 4 needs a newer one, see [Running each platform](#running-each-platform)).

1. Create a virtual environment and install the packages. On Windows:

   ```powershell
   py -3.15 -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   npm install
   ```

   On Mac or Linux, the first two lines are `python3.15 -m venv .venv` and `source .venv/bin/activate`.
2. Copy `.env.example` to `.env`, and choose `AUT_USERNAME`, `AUT_PASSWORD` and `AUT_DBPASSWORD` in it. Docker creates
   Grafana and MySQL with them.
3. Start Grafana and MySQL, and run the tests:

   ```bash
   docker compose up -d --wait
   pytest test_cases/test_api.py test_cases/test_web_db.py test_cases/test_web.py
   ```

The web tests expect a fresh Grafana. To reset it, or after changing the passwords in `.env`, run `docker compose down -v`
and start again. `pytest` without file names runs all the platforms, and needs everything in the table below.

# Reports
The Allure report opens in the browser at the end of every run and shows that run. `AUT_OPEN_REPORT=no` turns it off.
To collect several runs in one report, add `--alluredir=allure-output`. `npm run report` opens the last report again.

* The tests are grouped by platform, and the mobile tests also show it as a `Platform` parameter.
* Every verification step has a screenshot. The API steps have the request and the response instead.
* The Grafana login is hidden in the steps.

A new test class needs a line in `pytest_collection_modifyitems` in [conftest.py](test_cases/conftest.py), with its platform and name.

# Manual tests
[Manual tests of the demo app](test_cases/manual_tests_demo_app.md): 11 test cases with steps and expected results, 8 of them are automated.

# Configuration
Defaults are in `configuration/data.xml`. Any value can be overridden with an environment variable, or a line in `.env`,
named `AUT_` + the node name in upper case, for example `AUT_BROWSER=firefox` or `AUT_HEADLESS=yes`.
Passwords and API keys belong only there. The visual test is skipped when `AUT_APPLITOOLSAPI` is not set.

# Choosing what to test
`AUT_PLATFORM` chooses the app or system: `all` (default), `web`, `api`, `db`, `android`, `ios`, `electron` or `windows`.
For example, in PowerShell:

```powershell
$env:AUT_PLATFORM='api'; pytest
```

In GitHub, open [Actions > Tests](https://github.com/barkadosh/test_automation_final_project/actions/workflows/tests.yml),
click **Run workflow** and choose the platform. The link to its report is in the **Summary** of the run.

Every platform has an online report of its own, from the last time that only this platform ran
(a link works after the first such run on `master`):
[Web](https://barkadosh.github.io/test_automation_final_project/web/), [Android](https://barkadosh.github.io/test_automation_final_project/android/), [iOS](https://barkadosh.github.io/test_automation_final_project/ios/), [DB](https://barkadosh.github.io/test_automation_final_project/db/), [API](https://barkadosh.github.io/test_automation_final_project/api/), [Electron](https://barkadosh.github.io/test_automation_final_project/electron/).

# Running each platform
| Tests | Needs |
|---|---|
| `test_api.py`, `test_web.py` | Grafana 13.4.1 (Docker) |
| `test_web_db.py` | Grafana and MySQL (Docker) |
| `test_mobile.py` on Android | `npm install -g appium`, `appium driver install uiautomator2`, `appium --port 4730 --base-path /wd/hub` |
| `test_mobile.py::TestDemoApp` on iOS | The same with the `xcuitest` driver, on a Mac with Xcode |
| `test_electron.py` | Windows, the installed [app](Apps/TodoList-Setup.exe) and [electrondriver 9.1.1](https://github.com/electron/electron/releases/tag/v9.1.1) (`chromedriver-v9.1.1-win32-x64.zip`). Set their paths in `AUT_ELECTRON_APP` and `AUT_ELECTRON_DRIVER` |
| `test_desktop.py` | Windows in developer mode, [WinAppDriver](https://github.com/microsoft/WinAppDriver/releases), `appium driver install windows`, `appium` |

**Appium 4** needs Node.js 22.22.2+, 24.15+ or 26+. With an older one, use Appium 3 for Android:
`npm install -g appium@3` and `appium driver install uiautomator2@8.7.3`.

**Android:** Appium needs `ANDROID_HOME` (the Android SDK folder) and `JAVA_HOME` (Android Studio has Java in its `jbr` folder).

**Android emulator:** create a virtual device in Android Studio and set `AUT_ANDROID_EMULATOR` to its name
(`emulator -list-avds`). Appium starts it and installs the app. Leave it empty to use a
real phone, or an emulator that is already open.

**iOS simulator:** set `AUT_MOBILE_DEVICE=ios`, `AUT_IOS_SIMULATOR` (for example `iPhone 17`), `AUT_IOS_VERSION`, and
`AUT_APPIUM_SERVER` if the Mac is another machine.

# CI
[GitHub Actions](.github/workflows/tests.yml) runs the API, DB, web, Android emulator, iOS simulator and Electron tests on every push to `master`
and every pull request, and attaches the Allure reports to the run. The desktop and visual tests don't run there.

A run of all the platforms on `master` also publishes one report to
[GitHub Pages](https://barkadosh.github.io/test_automation_final_project/), and publishes it again with the iOS results
when they are ready. This needs Settings > Pages > Source: "GitHub Actions", once.

The pipeline needs these secrets, in Settings > Secrets and variables > Actions: `GRAFANA_USERNAME`, `GRAFANA_PASSWORD`
and `DB_PASSWORD`. Choose any values, the pipeline creates a new Grafana and MySQL with them on every run. Don't use `admin`
as the username, GitHub hides that word everywhere in the logs.

The Jenkins setup is described in [WIKI](WIKI).
