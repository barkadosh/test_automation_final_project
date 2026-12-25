import allure

from PageObject.base_page import DBActions
from PageObject.Web.login_page import LoginFlows


class DBConstants:
    VALID_USER = 'correct'  # The comment of the user that can log in


# A database has no web elements, its elements are the table and the columns
class DBElements:
    TABLE = 'UsersFinalProjectAut'
    NAME = 'name'
    PASSWORD = 'password'
    COMMENT = 'comment'


class DBFlows:
    @staticmethod
    @allure.step('Login to grafana via data base flow')
    def login_grafana_via_db():
        result = DBActions.get_query_result([DBElements.NAME, DBElements.PASSWORD], DBElements.TABLE,
                                            DBElements.COMMENT, DBConstants.VALID_USER)
        LoginFlows.login_flow(result[0][0], result[0][1])
