# documentation : https://grafana.com/docs/grafana/latest/developers/http_api/team/#get-team-by-id
# curl http://admin:admin@localhost:3000/api/teams/search?name=test (view in cmd)
# To run: python -m pytest test_api.py -m run_this --alluredir=allure-output

import allure
import pytest

from PageObject.API.api_page import APIConstants, APIFlows
from PageObject.base_page import Verifications


# Delete leftovers, so the tests can run again after a failure
@pytest.fixture(scope='class', autouse=True)
def clean_teams():
    def delete_teams():
        for name in (APIConstants.TEAM_NAME, APIConstants.UPDATED_TEAM_NAME):
            for team in APIFlows.get_value_from_api(name, ['teams']):
                APIFlows.delete_team(team['id'])

    delete_teams()
    yield
    delete_teams()


class TestApi:
    @allure.title('TC01: Create team & verify status code')
    @allure.description('This test create new team in grafana')
    def test_create_and_verify_team(self):
        actual = APIFlows.create_team(APIConstants.TEAM_NAME, APIConstants.TEAM_EMAIL)
        Verifications.verify_equals(actual, APIConstants.STATUS_OK)

    @allure.title('TC02: Verify team name')
    @allure.description('This test verify grafana team name')
    def test_verify_team_name(self):
        actual = APIFlows.get_value_from_api(APIConstants.TEAM_NAME, ['teams', 0, 'name'])
        Verifications.verify_equals(actual, APIConstants.TEAM_NAME)

    @allure.title('TC03: Update team name')
    @allure.description('This test update grafana team name')
    def test_update_team_name(self):
        team_id = APIFlows.get_value_from_api(APIConstants.TEAM_NAME, ['teams', 0, 'id'])
        actual = APIFlows.update_team(APIConstants.UPDATED_TEAM_NAME, APIConstants.TEAM_EMAIL, team_id)
        Verifications.verify_equals(actual, APIConstants.STATUS_OK)

    @allure.title('TC04: Verify updated team name')
    @allure.description('This test verify grafana updated team name')
    def test_verify_updated_team_name(self):
        actual = APIFlows.get_value_from_api(APIConstants.UPDATED_TEAM_NAME, ['teams', 0, 'name'])
        Verifications.verify_equals(actual, APIConstants.UPDATED_TEAM_NAME)

    @allure.title('TC05: Delete team')
    @allure.description('This test delete grafana team and verify it is gone')
    def test_delete_team(self):
        team_id = APIFlows.get_value_from_api(APIConstants.UPDATED_TEAM_NAME, ['teams', 0, 'id'])
        Verifications.verify_equals(APIFlows.delete_team(team_id), APIConstants.STATUS_OK)
        Verifications.verify_equals(APIFlows.get_value_from_api(APIConstants.UPDATED_TEAM_NAME, ['totalCount']), 0)
