# Full Stack Test Automation Project
[![Tests](https://github.com/barkadosh/test_automation_final_project/actions/workflows/tests.yml/badge.svg)](https://github.com/barkadosh/test_automation_final_project/actions/workflows/tests.yml)

This is a final test automation project for a Full Stack Test Automation Course in Python. 
This project covers:
* Functional and Visual test cases on Web and Mobile Apps.
* Functional test on Electron and Desktop Apps.
* API testing on a web service.
* Data testing on MySQL Data Base.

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
* Support of IOS and Android. 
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
* [ToDo List](https://github.com/barkadosh/test_automation_final_project/blob/master/Apps/TodoList-Setup.exe) - Electron app.
* Windows Calculator - Desktop app.

# Project structure
```
PageObject/          Page objects, with the workflows (steps) of each platform next to them
  Android/  iOS/  Web/  Electron/  Desktop/  API/  DB/
basepage/            Actions and verifications that all the platforms share
utilities/
  manage_pages/      Creates the page objects: web, mobile, electron, desktop, api, db
test_cases/          The tests and their fixtures
configuration/       data.xml and the SQL of the test database
ddt/                 Test data
```

# Getting started
You need Python 3.15, Docker, and Node.js 22.18+ (for Allure and Appium).

```bash
pip install -r requirements.txt
npm install
docker compose up -d --wait
```

Copy `.env.example` to `.env` and set `AUT_DBPASSWORD=local-only` (the password of the Docker database). Then:

```bash
pytest test_cases/test_api.py test_cases/test_web_db.py test_cases/test_web.py --alluredir=allure-output
npm run report
```

The web tests expect a fresh Grafana: `docker compose down -v` resets it.

# Configuration
Defaults are in `configuration/data.xml`. Any value can be overridden with an environment variable, or a line in `.env`,
named `AUT_` + the node name in upper case, for example `AUT_BROWSER=firefox` or `AUT_HEADLESS=yes`.
Passwords and API keys belong only there. The visual test is skipped when `AUT_APPLITOOLSAPI` is not set.

# Running each platform
| Tests | Needs |
|---|---|
| `test_api.py`, `test_web.py` | Grafana 13.4.1 (Docker) |
| `test_web_db.py` | Grafana and MySQL (Docker) |
| `test_mobile.py` on Android | `npm install -g appium`, `appium driver install uiautomator2`, `appium --port 4730 --base-path /wd/hub` |
| `test_mobile.py` on iOS | The same with the `xcuitest` driver, on a Mac with Xcode, and an iOS build of the app |
| `test_electron.py` | Windows, the installed app and [electrondriver 9.1.1](https://github.com/electron/electron/releases/tag/v9.1.1) (`chromedriver-v9.1.1-win32-x64.zip`) |
| `test_desktop.py` | Windows, WinAppDriver, `appium driver install windows`, `appium` |

**Android emulator:** create a virtual device in Android Studio and set `AUT_ANDROID_EMULATOR` to its name
(`emulator -list-avds`). Appium starts it and installs the app. Leave it empty to use a real phone.

**iOS simulator:** set `AUT_MOBILE_DEVICE=ios`, `AUT_IOS_SIMULATOR` (for example `iPhone 16`), `AUT_IOS_APP`, and
`AUT_APPIUM_SERVER` if the Mac is another machine.

# CI
[GitHub Actions](.github/workflows/tests.yml) runs the API, DB, web and Android emulator tests on every pull request,
and attaches the Allure report to the run. The Jenkins setup is described in [WIKI](WIKI).
