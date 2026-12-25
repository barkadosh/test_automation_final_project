import allure

import utilities.manage_pages.api as page
from basepage.api_actions import APIActions
from utilities.common_ops import get_data

user = get_data('Username')
password = get_data('Password')


class APIFlows:
    @staticmethod
    @allure.step('Get value from Grafana api flow')
    def get_value_from_api(name, nodes):
        response = APIActions.get(page.api_teams.get_search(), user, password, params={'name': name})
        return APIActions.extract_value_from_response(response, nodes)

    @staticmethod
    @allure.step('Create new team in Grafana')
    def create_team(name, email):
        payload = {'name': name, 'email': email}
        status_code = APIActions.post(page.api_teams.get_teams(), payload, user, password)
        return status_code

    @staticmethod
    @allure.step('update team in Grafana')
    def update_team(name, email, id):
        payload = {'name': name, 'email': email}
        status_code = APIActions.put(page.api_teams.get_team(id), payload, user, password)
        return status_code

    @staticmethod
    @allure.step('Delete team in Grafana')
    def delete_team(id):
        status_code = APIActions.delete(page.api_teams.get_team(id), user, password)
        return status_code
