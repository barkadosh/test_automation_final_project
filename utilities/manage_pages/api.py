from PageObject.API.teams_api import TeamsApi
from utilities.common_ops import get_data

# API objects: the endpoints of every resource
api_teams = TeamsApi(get_data('Url'))
