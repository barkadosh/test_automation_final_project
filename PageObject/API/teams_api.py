class TeamsApi:
    def __init__(self, url):
        self.teams = url + 'api/teams'

    def get_teams(self):
        return self.teams

    def get_team(self, team_id):
        return f'{self.teams}/{team_id}'

    def get_search(self):
        return f'{self.teams}/search'
