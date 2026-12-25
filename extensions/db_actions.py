import allure

import test_cases.conftest as conf

class DBActions:
    @staticmethod
    @allure.step('Query Builder - WHERE statement')
    # SELECT columns From table WHERE where_name = %s, the connector fills in the value safely
    def query_builder(columns, table, where_name):
        cols = ','.join(columns)
        query = f'SELECT {cols} FROM {table} WHERE {where_name} = %s;'

        return query

    @staticmethod
    @allure.step('Get query result')
    def get_query_result(columns, table, where_name, where_value):
        query = DBActions.query_builder(columns, table, where_name)
        db_cursor = conf.db_connector.cursor()
        db_cursor.execute(query, (where_value,))
        result = db_cursor.fetchall()
        return result
