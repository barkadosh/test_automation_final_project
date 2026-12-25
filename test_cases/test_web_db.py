import allure

import pytest
from PageObject.DB.db_page import DBFlows
from PageObject.Web.main_page import MainConstants, MainFlows


# Run command: python -m pytest test_web_db.py -s -v --alluredir=allure-output
# Notice: need to be run only with command line when starting grafana server with subprocess
@pytest.mark.usefixtures('init_web_driver', 'init_db_connector')
class TestWebDB:
    @allure.title('Test01: Login to grafana via DB')
    @allure.description('This test verify login using elements taking from DB')
    def test_verify_login_db(self):
        DBFlows.login_grafana_via_db()
        MainFlows.verify_grafana_title(MainConstants.TITLE)
