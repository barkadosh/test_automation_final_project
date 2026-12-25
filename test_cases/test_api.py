# documentation : https://grafana.com/docs/grafana/latest/developers/http_api/team/#get-team-by-id
# curl http://admin:admin@localhost:3000/api/teams/search?name=test (view in cmd)
# To run: python -m pytest test_api.py -m run_this --alluredir=allure-output

import allure
import pytest

from basepage.verifications import Verifications
from PageObject.API.api_flows import APIFlows

team_name = 'Test api'
updated_team_name = team_name + 'bar'
team_email = 'testapi@gmail.com'


# Delete leftovers, so the tests can run again after a failure
@pytest.fixture(scope='class', autouse=True)
def clean_teams():
    def delete_teams():
        for name in (team_name, updated_team_name):
            for team in APIFlows.get_value_from_api(name, ['teams']):
                APIFlows.delete_team(team['id'])

    delete_teams()
    yield
    delete_teams()


class TestApi:
    @allure.title('TC01: Create team & verify status code')
    @allure.description('This test create new team in grafana')
    def test_create_and_verify_team(self):
        actual = APIFlows.create_team(team_name, team_email)
        Verifications.verify_equals(actual, 200)

    @allure.title('TC02: Verify team name')
    @allure.description('This test verify grafana team name')
    def test_verify_team_name(self):
        actual = APIFlows.get_value_from_api(team_name, ['teams', 0, 'name'])
        Verifications.verify_equals(actual, team_name)

    @allure.title('TC03: Update team name')
    @allure.description('This test update grafana team name')
    def test_update_team_name(self):
        team_id = APIFlows.get_value_from_api(team_name, ['teams', 0, 'id'])
        actual = APIFlows.update_team(updated_team_name, team_email, team_id)
        Verifications.verify_equals(actual, 200)

    @allure.title('TC04: Verify updated team name')
    @allure.description('This test verify grafana updated team name')
    def test_verify_updated_team_name(self):
        actual = APIFlows.get_value_from_api(updated_team_name, ['teams', 0, 'name'])
        Verifications.verify_equals(actual, updated_team_name)

    @allure.title('TC05: Delete team')
    @allure.description('This test delete grafana team and verify it is gone')
    def test_delete_team(self):
        team_id = APIFlows.get_value_from_api(updated_team_name, ['teams', 0, 'id'])
        Verifications.verify_equals(APIFlows.delete_team(team_id), 200)
        Verifications.verify_equals(APIFlows.get_value_from_api(updated_team_name, ['totalCount']), 0)
