import allure_commons

from utilities.common_ops import get_data

HIDDEN = '********'
LOGIN_NODES = ('Username', 'Password', 'DBPassword', 'ApplitoolsAPI')
DEFAULT_LOGIN = 'admin'  # The known default of Grafana. It is not a secret, and it is part of many names in the code


###########################################
# Function Name: hide_login
# Function Description: This function hides a value when it is a username, a password or a key of the tests
###########################################
def hide_login(value):
    return HIDDEN if value and value in [get_data(node) for node in LOGIN_NODES] else value


#################################################################################################
# Allure saves the parameters of every step, also the logins, and the report can be public.    #
# This class hides them before the results are saved                                           #
#################################################################################################
class HidePasswords:
    def __init__(self):
        values = [get_data(node) for node in LOGIN_NODES]
        self.secrets = [value for value in values if value and value != DEFAULT_LOGIN]

    def hide_in_text(self, text):
        for secret in self.secrets:
            text = text.replace(secret, HIDDEN) if text else text
        return text

    def hide_in_item(self, item):
        for parameter in item.parameters:
            is_login = hide_login(parameter.value.strip("'")) == HIDDEN  # Allure saves a text with quotes around it
            if is_login or 'password' in parameter.name.lower():
                parameter.value = HIDDEN
            else:
                parameter.value = self.hide_in_text(parameter.value)
        if item.statusDetails:
            item.statusDetails.message = self.hide_in_text(item.statusDetails.message)
            item.statusDetails.trace = self.hide_in_text(item.statusDetails.trace)
        for step in item.steps:
            self.hide_in_item(step)

    @allure_commons.hookimpl(tryfirst=True)
    def report_result(self, result):
        self.hide_in_item(result)

    @allure_commons.hookimpl(tryfirst=True)
    def report_container(self, container):
        for fixture in container.befores + container.afters:
            self.hide_in_item(fixture)
