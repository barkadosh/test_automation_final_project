import allure
from requests.auth import HTTPBasicAuth

import requests

header = {'Content-Type': 'application/json'}
TIMEOUT = 30  # seconds


class APIActions:
    @staticmethod
    @allure.step('GET Request')
    def get(path, user, password, params=None):
        response = requests.get(path, params=params, timeout=TIMEOUT, auth=HTTPBasicAuth(user, password))
        return response

    @staticmethod
    @allure.step('Extract a value from the response')
    def extract_value_from_response(response, nodes):
        value = response.json()
        for node in nodes:
            value = value[node]
        return value

    @staticmethod
    @allure.step('POST Request')
    def post(path, payload, user, password):
        response = requests.post(path, json=payload, headers=header, timeout=TIMEOUT, auth=HTTPBasicAuth(user, password))
        return response.status_code

    @staticmethod
    @allure.step('PUT Request')
    def put(path, payload, user, password):
        response = requests.put(path, json=payload, headers=header, timeout=TIMEOUT, auth=HTTPBasicAuth(user, password))
        return response.status_code

    @staticmethod
    @allure.step('DELETE Request')
    def delete(path, user, password):
        response = requests.delete(path, timeout=TIMEOUT, auth=HTTPBasicAuth(user, password))
        return response.status_code

