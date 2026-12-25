import allure

from PageObject.base_page import APIActions
from utilities.common_ops import get_data


class APIConstants:
    URL = get_data('Url')
    USER = get_data('Username')
    PASSWORD = get_data('Password')
    STATUS_OK = 200
    TEAM_NAME = 'Test api'
    UPDATED_TEAM_NAME = TEAM_NAME + 'bar'
    TEAM_EMAIL = 'testapi@gmail.com'


# An API has no web elements, its elements are the endpoints
class APIElements:
    TEAMS = APIConstants.URL + 'api/teams'
    SEARCH = TEAMS + '/search'

    @staticmethod
    def get_team(team_id):
        return f'{APIElements.TEAMS}/{team_id}'


class APIFlows:
    @staticmethod
    @allure.step('Get value from Grafana api flow')
    def get_value_from_api(name, nodes):
        response = APIActions.get(APIElements.SEARCH, APIConstants.USER, APIConstants.PASSWORD,
                                  params={'name': name})
        return APIActions.extract_value_from_response(response, nodes)

    @staticmethod
    @allure.step('Create new team in Grafana')
    def create_team(name, email):
        payload = {'name': name, 'email': email}
        status_code = APIActions.post(APIElements.TEAMS, payload, APIConstants.USER, APIConstants.PASSWORD)
        return status_code

    @staticmethod
    @allure.step('update team in Grafana')
    def update_team(name, email, id):
        payload = {'name': name, 'email': email}
        status_code = APIActions.put(APIElements.get_team(id), payload, APIConstants.USER, APIConstants.PASSWORD)
        return status_code

    @staticmethod
    @allure.step('Delete team in Grafana')
    def delete_team(id):
        status_code = APIActions.delete(APIElements.get_team(id), APIConstants.USER, APIConstants.PASSWORD)
        return status_code
