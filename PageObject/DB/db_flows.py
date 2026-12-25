import allure

import utilities.manage_pages.db as page
from basepage.db_actions import DBActions
from PageObject.Web.web_flows import WebFlows


class DBFlows:
    @staticmethod
    @allure.step('Login to grafana via data base flow')
    def login_grafana_via_db():
        users = page.db_users
        result = DBActions.get_query_result([users.name, users.password], users.table, users.comment, 'correct')
        WebFlows.login_flow(result[0][0], result[0][1])